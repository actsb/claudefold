#!/usr/bin/env python3
"""Google index status of every live post and page (owner request, 2026-12-17), compared with the lookup of the week before.

Used by scripts/gsc_report.py, which puts the section in daily/metrics/search-console.md. Each lookup is kept in
daily/metrics/index-status-<date>.json. Google only tells today's state, so a lookup cannot be made for a past date.

Credentials: those of gsc_report.py plus BLOGGER_REFRESH_TOKEN, for the list of live posts and pages. Values are never printed.
Google allows 2,000 lookups a day and 600 a minute for this site; one takes about 6 seconds, so 12 at a time is about 115 a minute.
"""
import collections, concurrent.futures, datetime as dt, json, pathlib, sys, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from metrics_snapshot import BLOG_ID, OUT, get, tok

SITE = "https://acts39.blogspot.com/"
INSPECT = "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"
TRIES, WEEK_AGO, MAX_FAILED = 3, 4, 0.1   # a lookup 4 or more days old is last week's; a run with more than 10% failures is not kept
FAILED = "lookup failed"
KO = {"Submitted and indexed": "색인됨", "Indexed, not submitted in sitemap": "색인됨(사이트맵에 없음)",
      "Crawled - currently not indexed": "읽었지만 색인 안 함", "Discovered - currently not indexed": "주소만 알고 아직 안 읽음",
      "URL is unknown to Google": "구글이 모름", "Redirect error": "리디렉션 오류", FAILED: "조회 실패"}

def live_urls(token):
    urls = {"/": "page"}
    for kind in ("posts", "pages"):
        page = ""
        while True:
            r = get(f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/{kind}?status=live&fetchBodies=false&maxResults=100" + (f"&pageToken={page}" if page else ""), token)
            if "error" in r: raise RuntimeError(f"Blogger list of {kind}: HTTP {r['error']}")
            urls.update({urllib.parse.urlsplit(i["url"]).path: kind[:-1] for i in r.get("items", [])})
            page = r.get("nextPageToken")
            if not page: break
    return urls

def inspect(token, path):
    body = json.dumps({"inspectionUrl": SITE + path.lstrip("/"), "siteUrl": SITE}).encode()
    for n in range(TRIES):
        try:
            req = urllib.request.Request(INSPECT, body, {"Authorization": "Bearer " + token, "Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=60))["inspectionResult"]["indexStatusResult"]
            state = r.get("coverageState") or "no state given"
            return {"state": state, "indexed": r.get("verdict") == "PASS" or state.startswith("Indexed"), "crawled": (r.get("lastCrawlTime") or "")[:10] or None}
        except urllib.error.HTTPError as e:
            error = f"HTTP {e.code}"
            if e.code not in (429, 500, 502, 503, 504): break
        except (OSError, ValueError, KeyError) as e:
            error = str(getattr(e, "reason", e)) or type(e).__name__
        if n < TRIES - 1: time.sleep(5 * (n + 1))
    return {"state": FAILED, "indexed": None, "crawled": None, "error": error}

def take(gsc_token):
    """Look up every live address. Raises RuntimeError when the result would be too incomplete to compare."""
    urls = live_urls(tok("BLOGGER"))
    home = inspect(gsc_token, "/")   # one address first, so a blocked host or a used-up quota fails at once
    if home["state"] == FAILED: raise RuntimeError("URL Inspection API: " + home["error"])
    rest = [p for p in urls if p != "/"]
    with concurrent.futures.ThreadPoolExecutor(12) as ex: found = dict(zip(rest, ex.map(lambda p: inspect(gsc_token, p), rest)))
    found["/"] = home
    bad = [r["error"] for r in found.values() if r["state"] == FAILED]
    if len(bad) > MAX_FAILED * len(found): raise RuntimeError(f"URL Inspection API: {len(bad)} of {len(found)} lookups failed, first: {bad[0]}")
    return {"taken": str(dt.datetime.now(dt.timezone.utc).date()), "urls": {p: {"kind": urls[p], **found[p]} for p in sorted(urls)}}

def save(snap):
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"index-status-{snap['taken']}.json"
    f.write_text(json.dumps(snap, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return f

def baseline(day):
    """The newest lookup at least WEEK_AGO days older than `day`; if there is none, the newest earlier one."""
    days = sorted(f.stem[len("index-status-"):] for f in OUT.glob("index-status-*.json"))
    earlier = [d for d in days if d < day]
    if not earlier: return None
    limit = str(dt.date.fromisoformat(day) - dt.timedelta(days=WEEK_AGO))
    pick = ([d for d in earlier if d <= limit] or earlier)[-1]
    return json.loads((OUT / f"index-status-{pick}.json").read_text(encoding="utf-8"))

def counts(snap):
    c = collections.Counter()
    for u in snap["urls"].values():
        c[u["kind"], "all"] += 1; c[u["kind"], "indexed"] += bool(u["indexed"])
        c[u["kind"], "never"] += u["state"] != FAILED and not u["crawled"]
        c[u["kind"], "refused"] += u["state"] == "Crawled - currently not indexed"
    return c

def changes(cur, prev):
    """Addresses that entered or left Google's index. A failed lookup is never read as a change."""
    new, lost = [], []
    for p, u in cur["urls"].items():
        old = prev["urls"].get(p)
        if u["indexed"] and not (old and old["indexed"]): new.append((p, "지난 조회 뒤 발행" if not old else KO.get(old["state"], old["state"]) + " → 색인됨"))
        if old and old["indexed"] and u["indexed"] is False: lost.append((p, "지금: " + KO.get(u["state"], u["state"])))
    gone = [(p, "공개 목록에 없음(삭제, 비공개 또는 주소 변경)") for p, u in prev["urls"].items() if u["indexed"] and p not in cur["urls"]]
    return new, lost + gone

def summary(cur, prev):
    c, p = counts(cur), counts(prev) if prev else None
    rows = [("색인된 글", "post", "indexed"), ("색인된 페이지(홈 포함)", "page", "indexed"), ("구글이 읽었지만 색인 안 한 글", "post", "refused"), ("구글이 한 번도 읽지 않은 글", "post", "never")]
    def row(name, kind, what):
        now = f"{c[kind, what]} / {c[kind, 'all']}"
        if not p: return f"| {name} | — | {now} | — |"
        d = c[kind, what] - p[kind, what]
        return f"| {name} | {p[kind, what]} / {p[kind, 'all']} | {now} | {f'{d:+d}' if d else '0'} |"
    return "\n".join([f"| 색인 | 지난 조회 ({prev['taken'] if prev else '없음'}) | 이번 조회 ({cur['taken']}) | 변화 |", "|---|---|---|---|"] + [row(*r) for r in rows])

def change_lines(cur, prev):
    out = [] if prev else ["- 비교할 지난 조회가 없어, 다음 실행부터 변화를 표시합니다."]
    for title, items in zip(("새로 색인됨", "색인에서 빠짐"), changes(cur, prev) if prev else ()):
        out.append(f"- **{title}:** {len(items)}개" if items else f"- **{title}:** 없음")
        out += [f"  - [{p}]({SITE}{p.lstrip('/')}) ({why})" for p, why in items]
    failed = [p for p, u in cur["urls"].items() if u["state"] == FAILED]
    if failed: out.append(f"- **조회 실패:** {len(failed)}개. 색인된 수에 들어 있지 않으며, 빠진 것으로 세지 않았습니다: " + ", ".join(failed))
    return "\n".join(out)

def section(cur, prev):
    state = collections.Counter((u["kind"], u["state"]) for u in cur["urls"].values())
    order = list(KO); names = sorted({s for _, s in state}, key=lambda s: (order.index(s) if s in order else len(order), s))
    table = "\n".join(f"| {KO.get(s, s)} | {state['post', s]} | {state['page', s]} |" for s in names)
    return (f"{summary(cur, prev)}\n\n{change_lines(cur, prev)}\n\n| 지금 상태 | 글 | 페이지 |\n|---|---|---|\n{table}\n")
