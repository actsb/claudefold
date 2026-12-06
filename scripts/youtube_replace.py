#!/usr/bin/env python3
"""Replace a scheduled, not yet published Short with its rebuilt file (YouTube cannot swap the video of an upload).

  python3 scripts/youtube_replace.py ep9 [ep10 ...]

For each episode in shorts/youtube-ids.json: checks through the API that the recorded video is still private with a publish
time in the future (a published video is never replaced: its views and comments would be lost), uploads shorts/<ep>.mp4 as a
new private video with the same publish time (titles, 11-language metadata, subtitles, thumbnail through youtube_upload.py),
records the new ID, then deletes the old video. Upload first, delete second: a failed upload leaves the old video in place.
Quota: about 4,150 units per Short (upload 1,600, 6 captions 2,400, delete 50).
"""
import datetime, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import youtube_upload as U

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDS = ROOT / "shorts" / "youtube-ids.json"
LOG = ROOT / "shorts" / "uploads.json"

def main(eps):
    tok = U.token()
    for ep in eps:
        ids = json.loads(IDS.read_text(encoding="utf-8")); e = ids[ep]; old, at = e.get("id"), e.get("publish_at")
        if not (old and at): sys.exit(f"{ep}: no scheduled upload recorded")
        if e.get("finished") is False: sys.exit(f"{ep}: the earlier upload is unfinished; run youtube_schedule.py first")
        items = U.call(tok, "GET", f"{U.API}/videos?part=status&id={old}")["items"]
        when = datetime.datetime.fromisoformat(at.replace("Z", "+00:00"))
        if items:
            st = items[0]["status"]
            if st.get("privacyStatus") != "private" or when <= datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30):
                sys.exit(f"{ep}: {old} is {st.get('privacyStatus')}, publishing {at}: not replaced")
        log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
        log.pop(ep, None); LOG.write_text(json.dumps(log, indent=1) + "\n", encoding="utf-8")
        def record(vid, finished):
            d = json.loads(IDS.read_text(encoding="utf-8")); x = d[ep]
            x.update({"id": vid, "url": f"https://youtube.com/shorts/{vid}", "replaced": old, "finished": finished})
            if finished: x.pop("finished")
            IDS.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        vid = U.upload(f"shorts/{ep}-youtube.json", "private", at, on_uploaded=lambda v: record(v, False))
        record(vid, True)
        if items: U.call(tok, "DELETE", f"{U.API}/videos?id={old}", raw=True)
        print(f"{ep}: {old} replaced by {vid}, private, publishes {at}")

if __name__ == "__main__":
    if not sys.argv[1:]: sys.exit(__doc__)
    main(sys.argv[1:])
