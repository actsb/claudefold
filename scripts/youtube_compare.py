#!/usr/bin/env python3
"""Compare the old Toon videos with the ones made under the 2026-12-06 plan (layout v2, content rules, 160-wpm voices).

  python3 scripts/youtube_compare.py [--write research/youtube-compare-YYYY-MM-DD.md]

Groups come from shorts/youtube-ids.json: a Short or season whose entry has "plan" (set when it is built under the new
rules) is NEW, every other published one is OLD. For each video it reads, through the YouTube Analytics API (scope
yt-analytics.readonly, already on the token): views in the first 48 hours, engaged views / views, average view percentage,
the audience still watching at 20% of the length, likes, shares and subscribers gained per 1,000 views, and the US share.
A group is compared only on videos that have been public for at least 48 hours. The decision rules are in
daily/toon-episodes.md ("구 방식 대 새 방식 비교").
"""
import datetime, json, pathlib, sys, urllib.parse, urllib.request, urllib.error
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import youtube_upload as U

ROOT = pathlib.Path(__file__).resolve().parent.parent
AN = "https://youtubeanalytics.googleapis.com/v2/reports?"
from zoneinfo import ZoneInfo
NY = ZoneInfo("America/New_York")
# 18:00 Shorts from the two-a-day weeks (Dec 6-11) are not part of the 2026-12-31 publish-time test
EARLY_18 = {"ep8", "ep10", "ep13", "ep16", "ep18", "ep21", "ep23", "ep25"}

def report(tok, **q):
    q = {"ids": "channel==MINE", "startDate": "2026-08-01", "endDate": datetime.date.today().isoformat(), **q}
    try: r = json.load(urllib.request.urlopen(urllib.request.Request(AN + urllib.parse.urlencode(q), headers={"Authorization": f"Bearer {tok}"})))
    except urllib.error.HTTPError as e: return []
    return r.get("rows") or []

def videos():
    ids = json.loads((ROOT / "shorts" / "youtube-ids.json").read_text(encoding="utf-8")); out = []
    for k, v in ids.items():
        if k.startswith("ep") and isinstance(v, dict) and v.get("id"): out.append((k, v, "short"))
    for k, v in ids.get("seasons", {}).items():
        if v.get("id"): out.append((k, v, "long"))
    for k, v, kind in out:
        meta = ROOT / "shorts" / f"{k}-youtube.json"
        m = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        v["_new"] = bool(v.get("plan") or m.get("plan"))
        v["_hook"] = v.get("hook_type") or m.get("hook_type") or ""
        at = v.get("publish_at")   # publish-time test (2026-12-31): Shorts published at 18:00 New York get "@18"
        if kind == "short" and at and datetime.datetime.fromisoformat(at.replace("Z", "+00:00")).astimezone(NY).hour == 18 and k not in EARLY_18:
            v["_hook"] += "@18"
    return out

def measure(tok, vid, start):
    f = f"video=={vid}"
    row = report(tok, metrics="views,engagedViews,averageViewPercentage,likes,shares,subscribersGained", filters=f)
    if not row: return None
    views, engaged, avp, likes, shares, subs = row[0]
    end48 = (start + datetime.timedelta(days=2)).isoformat()
    first = report(tok, metrics="views", filters=f, startDate=start.isoformat(), endDate=end48)
    ret = {round(a, 2): b for a, b in report(tok, metrics="audienceWatchRatio", dimensions="elapsedVideoTimeRatio", filters=f)}
    us = dict((c, n) for c, n in report(tok, metrics="views", dimensions="country", filters=f))
    per = lambda x: round(1000 * x / views, 1) if views else 0
    return {"views": views, "first48": first[0][0] if first else 0, "engaged": round(engaged / views, 2) if views else 0,
            "avp": round(avp, 1), "r20": round(ret.get(0.2, 0), 2), "likes_k": per(likes), "shares_k": per(shares),
            "subs_k": per(subs), "us": round(us.get("US", 0) / views, 2) if views else 0}

def main(a):
    tok = U.token(); now = datetime.datetime.now(datetime.timezone.utc); rows = []
    # Analytics lags two to three days behind: compare only videos whose first 48 hours are inside the data
    days = report(tok, dimensions="day", metrics="views", sort="day", startDate=(now.date() - datetime.timedelta(days=10)).isoformat())
    last = datetime.date.fromisoformat(max((d for d, v in days), default="2026-08-01")) if days else now.date()
    live = {}
    for k, v, kind in videos():
        at = v.get("publish_at") or (v.get("uploaded", "2026-11-24") + "T15:00:00Z")
        start = datetime.datetime.fromisoformat(at.replace("Z", "+00:00"))
        if now - start < datetime.timedelta(hours=48) or start.date() + datetime.timedelta(days=2) > last + datetime.timedelta(days=1):
            live[k] = (v["id"], "NEW" if v["_new"] else "OLD"); continue
        m = measure(tok, v["id"], start.date())
        if m: rows.append({"key": k, "kind": kind, "group": ("NEW-" + v["_hook"] if v["_hook"] else "NEW") if v["_new"] else "OLD", **m})
    cols = ["views", "first48", "engaged", "avp", "r20", "likes_k", "shares_k", "subs_k", "us"]
    lines = ["| video | kind | group | " + " | ".join(cols) + " |", "|" + "---|" * (3 + len(cols))]
    for r in rows: lines.append(f"| {r['key']} | {r['kind']} | {r['group']} | " + " | ".join(str(r[c]) for c in cols) + " |")
    lines += ["", "| kind | group | n | " + " | ".join(cols) + " |", "|" + "---|" * (3 + len(cols))]
    for kind in ("short", "long"):
        for g in ("OLD", "NEW") + tuple(sorted({r["group"] for r in rows} - {"OLD", "NEW"})):
            rs = [r for r in rows if r["kind"] == kind and r["group"] == g]
            if rs:
                med = lambda c: sorted(r[c] for r in rs)[len(rs) // 2]
                lines.append(f"| {kind} | {g} | {len(rs)} | " + " | ".join(str(med(c)) for c in cols) + " |")
    if live:
        st = {x["id"]: x["statistics"].get("viewCount") for x in U.call(tok, "GET", f"{U.API}/videos?part=statistics&id=" + ",".join(i for i, g in live.values()))["items"]}
        lines += ["", f"Analytics data ends {last}; not yet comparable (live view count from the Data API):",
                  ", ".join(f"{k} {g} {st.get(i, '?')}" for k, (i, g) in live.items())]
    text = "\n".join(lines)
    print(text)
    if "--write" in a:
        p = ROOT / a[a.index("--write") + 1]
        p.write_text(f"# Toon 구 방식 대 새 방식 ({now:%Y-%m-%d}, YouTube Analytics API)\n\n공개 48시간 이상 지난 영상만. 아래 표는 그룹별 중앙값.\n"
                     f"engaged = 참여 조회/조회, avp = 평균 시청 비율(%), r20 = 길이 20% 지점 남은 비율, *_k = 1,000회당, us = 미국 비중.\n\n{text}\n", encoding="utf-8")
        print("written", p)

if __name__ == "__main__":
    main(sys.argv[1:])
