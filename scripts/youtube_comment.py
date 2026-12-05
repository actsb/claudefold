#!/usr/bin/env python3
"""Post the Prof H Lab comment under each public Verdict Picks Toon video (owner templates, 2026-12-05), once.

  python3 scripts/youtube_comment.py            # every public video in shorts/youtube-ids.json without a comment yet
  python3 scripts/youtube_comment.py --dry-run  # print the comments only

Shorts: links in Shorts comments are not clickable, so the comment sends viewers to the channel profile (its description
links the blog) and to a Google search for "Verdict Picks <topic>". A recall or safety story gets the recall template.
Long-forms: links are clickable there, so the comment carries the blog, Recall Check and Price Check links.
YouTube's API cannot pin a comment: each one posted is listed in daily/chrome-tasks.md for the owner to pin in Studio.
A video whose publish_at is still ahead is skipped (comments on private videos are refused). Costs 50 quota units each.
"""
import datetime, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import youtube_upload as U

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDS = ROOT / "shorts" / "youtube-ids.json"
CHANNEL = "UC_U8SBTCVsVrJc-yyBuv4-Q"
BLOG = "https://acts39.blogspot.com"

def public(e):
    t = e.get("publish_at")
    return bool(e.get("id")) and (not t or datetime.datetime.fromisoformat(t.replace("Z", "+00:00")) <= datetime.datetime.now(datetime.timezone.utc))

def topic(e, queue):
    q = next((i for i in queue if i.get("key") == e.get("post")), {})
    t = q.get("title") or e.get("title", "")
    return t.split(":")[0].replace(" 2026", "").strip()

def text_for(name, e, queue):
    if name.startswith("season"):
        return ("📊 Every comparison table, model number and source from this season, plus today's prices:\n"
                f"👉 Verdict Picks: {BLOG}\n⚠️ Recall Check (search by brand or model number): {BLOG}/p/recall-check.html\n"
                f"💲 Price Check: {BLOG}/p/price-check.html\n\nWhich episode should we check next? Tell us below 👇")
    tp = topic(e, queue); recall = "recall" in (e.get("post", "") + tp).lower() or "safety" in tp.lower()
    if recall:
        return ("⚠️ Check if your device is on the CPSC recall list before you plug it in!\n\n"
                "Every recalled model number, the refund steps and safer picks are in one searchable list:\n"
                "👉 Tap Prof H Lab (our channel name) and open the Verdict Picks link, or search Google for \"Verdict Picks Recall Check\".\n\n"
                "Found your model number on the list? Tell us below 👇")
    return (f"📊 Want the full comparison table, the price worth paying and every source?\n\n"
            f"1️⃣ Tap Prof H Lab (our channel name) and open the Verdict Picks link.\n"
            f"2️⃣ Or search Google for: \"Verdict Picks {tp}\"\n\n"
            "Which model are you considering? Drop the model number below and we'll check its track record 👇")

def main(dry):
    ids = json.loads(IDS.read_text(encoding="utf-8"))
    queue = json.loads((ROOT / "daily" / "queue.json").read_text(encoding="utf-8"))["queue"]
    todo = [(k, v) for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict)]
    todo += list(ids.get("seasons", {}).items())
    tok = None if dry else U.token()
    done = []
    for name, e in todo:
        if e.get("comment") or not public(e): continue
        txt = text_for(name, e, queue)
        if dry: print(f"--- {name} ({e['id']})\n{txt}\n"); continue
        mine = U.call(tok, "GET", f"{U.API}/commentThreads?part=snippet&videoId={e['id']}&maxResults=50")
        own = [c for c in mine.get("items", []) if c["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == CHANNEL]
        if own: cid = own[0]["id"]; print(f"{name}: our comment already there ({cid})"); new = False
        else:
            r = U.call(tok, "POST", f"{U.API}/commentThreads?part=snippet", json.dumps({"snippet": {"channelId": CHANNEL, "videoId": e["id"],
                       "topLevelComment": {"snippet": {"textOriginal": txt}}}}).encode())
            cid = r["id"]; print(f"{name}: comment posted ({cid})"); new = True
        ids = json.loads(IDS.read_text(encoding="utf-8"))
        tgt = ids["seasons"][name] if name.startswith("season") and name in ids.get("seasons", {}) else ids[name]
        tgt["comment"] = cid; IDS.write_text(json.dumps(ids, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        if new: done.append((name, e["id"]))
    if done:
        f = ROOT / "daily" / "chrome-tasks.md"
        f.write_text(f.read_text(encoding="utf-8") + "\n\n## Pin the Prof H Lab comment ({})\nYouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ".format(datetime.date.today())
                     + ", ".join(f"{n} (https://youtu.be/{v})" for n, v in done) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main("--dry-run" in sys.argv)
