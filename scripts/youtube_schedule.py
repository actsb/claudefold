#!/usr/bin/env python3
"""Upload the built-but-not-uploaded comic videos to Prof H Lab as PRIVATE with a scheduled publish time, one per day.

  python3 scripts/youtube_schedule.py --plan                    # print the schedule, upload nothing
  python3 scripts/youtube_schedule.py --limit 1                 # upload the first one only (check in Studio that it says "Scheduled", not locked)
  python3 scripts/youtube_schedule.py                           # upload the rest
Options: --start YYYY-MM-DD (first publish day, default tomorrow, New York time), --short 18:00, --long 10:00 (New York time),
         --only ep15,ep16 (subset).

Quota: one upload with 11 subtitle tracks costs about 6,100 of the default 10,000 daily units (upload 1,600, each caption 400),
so run it once a day with --limit 1 unless the project has more quota; an upload whose captions ran out of quota is recorded
with "finished": false and the next run finishes it first, keeping its publish time.
Order: the Season 2 long-form first (it is the related video of ep8-ep13), then the Shorts by episode number, one a day.
Each upload goes through scripts/youtube_upload.py (11-language titles, descriptions, tags, subtitles, thumbnail), and the
video ID is recorded in shorts/youtube-ids.json with "publish_at". Posts and the Toon page show a scheduled video only after
that time (publish_blogger.scheduled), so a private video is never embedded. Needs the YOUTUBE_* variables (youtube_upload.py).
"""
import datetime, json, pathlib, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDS = ROOT / "shorts" / "youtube-ids.json"
NY = ZoneInfo("America/New_York")

def entry(ids, x): return ids["seasons"][x] if x.startswith("season") else ids[x]

def todo(v): return not v.get("id") or v.get("finished") is False

def pending(ids, only):
    out = []
    for name, s in ids.get("seasons", {}).items():
        if todo(s) and (ROOT / "shorts" / f"{name}.mp4").exists(): out.append(name)
    eps = sorted((k for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict) and todo(v)
                  and (ROOT / "shorts" / f"{k}.mp4").exists()), key=lambda k: int(k[2:]))
    out += eps
    return [x for x in out if not only or x in only]

def plan(ids, items, start, short, long_):
    rows, day = [], start
    for x in items:
        e = entry(ids, x)
        if e.get("id"):                     # uploaded on an earlier run, captions not finished: keep its time
            t = datetime.datetime.fromisoformat(e["publish_at"].replace("Z", "+00:00")).astimezone(NY); rows.append((x, e["publish_at"], t)); continue
        hm = long_ if x.startswith("season") else short
        t = datetime.datetime.combine(day, datetime.time(*map(int, hm.split(":"))), NY)
        rows.append((x, t.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), t))
        if not x.startswith("season"): day += datetime.timedelta(days=1)   # the long-form shares its day with the first Short
    return rows

def main(a):
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    ids = json.loads(IDS.read_text(encoding="utf-8"))
    # first free day: tomorrow, or the day after the last Short already scheduled, so a run on a later day continues the series
    last = [datetime.datetime.fromisoformat(v["publish_at"].replace("Z", "+00:00")).astimezone(NY).date() for k, v in ids.items()
            if k.startswith("ep") and isinstance(v, dict) and v.get("publish_at")]
    free = max([datetime.datetime.now(NY).date() + datetime.timedelta(days=1)] + [d + datetime.timedelta(days=1) for d in last])
    start = datetime.date.fromisoformat(opt("--start", free.isoformat()))
    only = [x for x in opt("--only", "").split(",") if x]
    rows = plan(ids, pending(ids, only), start, opt("--short", "18:00"), opt("--long", "10:00"))
    for x, utc, t in rows: print(f"{x:8} publish {t:%Y-%m-%d %H:%M} New York ({utc})")
    if "--plan" in a or not rows: return
    import youtube_upload as U, youtube_localize as L
    def record(x, vid, utc, t, finished):
        ids = json.loads(IDS.read_text(encoding="utf-8")); e = entry(ids, x)
        e.update({"id": vid, "url": (f"https://youtu.be/{vid}" if x.startswith("season") else f"https://youtube.com/shorts/{vid}"),
                  "uploaded": t.date().isoformat(), "publish_at": utc, "finished": finished})
        if finished: e.pop("finished")
        IDS.write_text(json.dumps(ids, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x, utc, t in rows[: int(opt("--limit", len(rows)))]:
        meta = f"shorts/{x}-youtube.json"; done = entry(ids, x).get("id")
        if done: L.main(done, str(ROOT / meta)); vid = done          # finish the captions and the thumbnail of an earlier upload
        else: vid = U.upload(meta, "private", utc, on_uploaded=lambda v: record(x, v, utc, t, False))
        record(x, vid, utc, t, True)
        print(f"{x}: {vid} private, publishes {t:%Y-%m-%d %H:%M} New York")

if __name__ == "__main__":
    main(sys.argv[1:])
