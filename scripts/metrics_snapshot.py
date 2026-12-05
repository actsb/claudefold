#!/usr/bin/env python3
"""Before/after metrics for the 2026-12-05 changes (owner request): a snapshot of every number we can read without a
browser, saved to daily/metrics/<label>.json and compared by --compare.

  python3 scripts/metrics_snapshot.py snapshot <label> <start YYYY-MM-DD> <end YYYY-MM-DD>
  python3 scripts/metrics_snapshot.py compare <before-label> <after-label>    # prints a markdown table

Sources: Blogger API page views (blog-level 7-day, 30-day, all-time: Blogger has no per-post numbers), YouTube Data API
(channel totals) and YouTube Analytics API for the window (views, watch time, average view duration, subscribers, by day,
by video, by country, by traffic source), and the live site (posts, verdict boxes, favorites links). Credentials:
BLOGGER_* and YOUTUBE_* environment variables; values are never printed. Not available here: Search Console, GA4,
AdSense and Amazon Associates (owner dashboards: add their numbers by hand to the same JSON under "manual").
"""
import datetime, json, os, pathlib, re, sys, urllib.parse, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "daily" / "metrics"
BLOG_ID = "9072207571822466986"

def tok(prefix):
    cid = os.environ.get(f"{prefix}_CLIENT_ID") or os.environ.get("BLOGGER_CLIENT_ID")
    sec = os.environ.get(f"{prefix}_CLIENT_SECRET") or os.environ.get("BLOGGER_CLIENT_SECRET")
    d = urllib.parse.urlencode({"client_id": cid, "client_secret": sec, "refresh_token": os.environ[f"{prefix}_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d))["access_token"]

def get(url, t):
    try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": "Bearer " + t}), timeout=120))
    except urllib.error.HTTPError as e: return {"error": e.code, "body": e.read().decode()[:200]}

def snapshot(label, start, end):
    snap = {"label": label, "window": [start, end], "taken": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    bt = tok("BLOGGER")
    pv = get(f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/pageviews?range=7DAYS&range=30DAYS&range=all", bt)
    snap["blogger_pageviews"] = {c["timeRange"]: int(c["count"]) for c in pv.get("counts", [])}
    posts = get(f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/posts?status=live&fetchBodies=false&maxResults=200", bt)
    snap["live_posts"] = len(posts.get("items", []))
    yt = tok("YOUTUBE")
    ch = get("https://www.googleapis.com/youtube/v3/channels?part=statistics&mine=true", yt)["items"][0]["statistics"]
    snap["channel"] = {k: int(v) for k, v in ch.items() if isinstance(v, str) and v.isdigit()}
    def q(**p):
        p.update(ids="channel==MINE", startDate=start, endDate=end)
        r = get("https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode(p), yt)
        return r.get("rows", []) if "rows" in r else r
    tot = q(metrics="views,estimatedMinutesWatched,averageViewDuration,subscribersGained,subscribersLost,likes,comments,shares")
    snap["youtube_totals"] = dict(zip(["views", "minutes", "avg_view_s", "subs_gained", "subs_lost", "likes", "comments", "shares"], tot[0])) if isinstance(tot, list) and tot else tot
    snap["youtube_by_day"] = q(metrics="views", dimensions="day", sort="day")
    snap["youtube_by_video"] = q(metrics="views,averageViewDuration,averageViewPercentage", dimensions="video", sort="-views", maxResults=25)
    snap["youtube_by_country"] = q(metrics="views,estimatedMinutesWatched", dimensions="country", sort="-views", maxResults=15)
    snap["youtube_by_source"] = q(metrics="views", dimensions="insightTrafficSourceType", sort="-views")
    snap["youtube_external_to_blog"] = q(metrics="views", dimensions="insightTrafficSourceDetail", filters="insightTrafficSourceType==EXT_URL", sort="-views", maxResults=10)
    site = {"verdict_boxes": 0, "favorites_links": 0}
    ids = json.loads((ROOT / "shorts" / "youtube-ids.json").read_text(encoding="utf-8"))
    site["videos_with_id"] = sum(1 for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict) and v.get("id")) + sum(1 for v in ids.get("seasons", {}).values() if v.get("id"))
    for f in (ROOT / "posts").glob("*/post.html"):
        t = f.read_text(encoding="utf-8"); site["verdict_boxes"] += "VERDICT-BOX" in t
    site["queued_topics"] = sum(1 for e in json.loads((ROOT / "daily" / "queue.json").read_text(encoding="utf-8"))["queue"] if e.get("status") == "queued")
    snap["site"] = site
    snap["manual"] = {"search_console": None, "ga4": None, "adsense": None, "amazon_clicks": None, "amazon_orders": None, "pinterest": None}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{label}.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"daily/metrics/{label}.json written")

def compare(a, b):
    A = json.loads((OUT / f"{a}.json").read_text()); B = json.loads((OUT / f"{b}.json").read_text())
    rows = [("Blogger views, 7 days", A["blogger_pageviews"].get("SEVEN_DAYS"), B["blogger_pageviews"].get("SEVEN_DAYS")),
            ("Blogger views, 30 days", A["blogger_pageviews"].get("THIRTY_DAYS"), B["blogger_pageviews"].get("THIRTY_DAYS")),
            ("Live posts", A["live_posts"], B["live_posts"]), ("YouTube subscribers", A["channel"].get("subscriberCount"), B["channel"].get("subscriberCount"))]
    for k in ["views", "minutes", "avg_view_s", "subs_gained"]:
        rows.append((f"YouTube {k} ({A['window'][0]}..{A['window'][1]} vs {B['window'][0]}..{B['window'][1]})", (A["youtube_totals"] or {}).get(k), (B["youtube_totals"] or {}).get(k)))
    us = lambda S: next((r[1] for r in S["youtube_by_country"] if isinstance(r, list) and r[0] == "US"), 0) if isinstance(S["youtube_by_country"], list) else None
    rows.append(("YouTube views from the US", us(A), us(B)))
    print(f"| Metric | {a} | {b} | Change |\n|---|---|---|---|")
    for n, x, y in rows:
        ch = f"{(y - x) / x:+.0%}" if isinstance(x, (int, float)) and isinstance(y, (int, float)) and x else "—"
        print(f"| {n} | {x} | {y} | {ch} |")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["snapshot"]: snapshot(*a[1:4])
    elif a[:1] == ["compare"]: compare(a[1], a[2])
    else: sys.exit(__doc__)
