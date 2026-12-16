#!/usr/bin/env python3
"""Translate, upload and schedule the travel videos (shorts/travel/meta.json) on the Prof H Lab channel.

  python scripts/travel_upload.py --translate [id ...]   # 11-language titles and descriptions into shorts/travel/<id>-youtube.json (Gemini text)
  python scripts/travel_upload.py --subs [id ...]        # translated subtitle files .local/travel/video/<id>.<lang>.srt (6 languages, long-forms 11)
  python scripts/travel_upload.py --upload [id ...]      # upload as private with publishAt; skips a video already recorded
  python scripts/travel_upload.py --captions N [langs]   # add up to N caption tracks (400 quota units each), English first
  python scripts/travel_upload.py --status               # what YouTube has: privacy, time, processing, captions
  python scripts/travel_upload.py --meta [id ...]        # send the current title, description and translations again

Kept apart from youtube_schedule.py: IDs and times go to shorts/travel-ids.json, so the daily routine never picks these up.
Videos stay in .local/travel/video (the owner's own photos are not committed). Narration is synthetic, so containsSyntheticMedia is true.
"""
import json, pathlib, re, sys, urllib.error, urllib.request, uuid
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import toon_voice as V, youtube_upload as Y
ROOT = pathlib.Path(__file__).resolve().parent.parent; T = ROOT / "shorts" / "travel"; VID = ROOT / ".local" / "travel" / "video"; REC = ROOT / "shorts" / "travel-ids.json"
LANGS = {"es": "Spanish", "pt": "Portuguese (Brazil)", "fr": "French", "de": "German", "ja": "Japanese", "ko": "Korean", "zh-Hans": "Chinese (Simplified)", "hi": "Hindi", "id": "Indonesian", "vi": "Vietnamese"}
SUBS = ["id", "vi", "pt", "es", "ko"]
END = ("Our own photos, clips and timings from a winter group tour; faces are blurred. The narration is a synthetic AI voice (Google Gemini) and the music is made by our own script. "
       "Prices and rules checked in December 2026: check the official page before you go.")

def meta(): return json.loads((T / "meta.json").read_text(encoding="utf-8"))
def rec(): return json.loads(REC.read_text(encoding="utf-8")) if REC.exists() else {}
def save(r): REC.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
def posts(): return {p["key"]: p for p in json.loads((ROOT / "brand" / "travel-posts.json").read_text(encoding="utf-8"))["posts"]}
def gem(prompt):
    for i in range(3):
        r = V._post("gemini-3.1-pro-preview", {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseMimeType": "application/json"}})
        try: return json.loads(re.sub(r"^```(json)?|```$", "", "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought")).strip(), flags=re.M))
        except (KeyError, ValueError) as e: print("  retry", type(e).__name__)
    raise SystemExit("no usable translation")

def chapters(i):
    f = VID / f"{i}.info.json"
    if not i.startswith("long") or not f.exists(): return ""
    c = json.loads(f.read_text(encoding="utf-8"))["chapters"]; return "\n".join(f"{int(t) // 60}:{int(t) % 60:02d} {n}" for t, n in c)

def describe(i, m, x, end):
    """x: {"about", "facts", "guide", "chapters"} in the target language"""
    u = posts()[m["post"]].get("url", "").replace("http://", "https://")
    if not u: raise SystemExit(f"{i}: the post '{m['post']}' has no address yet")
    ch = f"\n\n{x['chapters']}" if x.get("chapters") else ""
    return f"{x['about']}\n\n{x['guide']}\n{u}\n\n{x['facts']}{ch}\n\n{end}\n\n{m['hashtags']}" + ("" if i.startswith("long") else " #Shorts")

def translate(ids):
    M = meta()
    for i in ids or M:
        m = M[i]; en = {"title": m["title"], "about": m["about"], "guide": "Prices, hours, sources and our timings:", "facts": m["facts"], "chapters": chapters(i), "end": END}
        out = gem("Translate this YouTube title and description into each language below for people planning a trip. Keep every number, price, currency amount, time and proper name exactly; keep the line breaks and the timestamps at the start of chapter lines; "
                  "'Georgia' is the country in the Caucasus, not the US state; titles natural and under 90 characters; no new facts. Answer with JSON {language code: {the same six keys}}.\n"
                  f"Languages: {json.dumps(LANGS)}\nText: {json.dumps(en, ensure_ascii=False)}")
        bad = [l for l in LANGS if l not in out or any(k not in out[l] for k in en) or len(out[l]["title"]) > 100]
        if bad: raise SystemExit(f"{i}: incomplete translation {bad}")
        (T / f"{i}-youtube.json").write_text(json.dumps({"id": i, "publish_at": m["at"], "post": m["post"], "languages": ["en"] + list(LANGS), "tags": m["tags"], "synthetic_voice": True, "text": {"en": en, **{l: out[l] for l in LANGS}}}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("translated", i, "|", out["ko"]["title"])

def titles(ids):
    """Second pass over the translated titles: one call per language, with the meaning spelled out."""
    M = meta(); clear = {i: M[i]["title"] for i in M}
    clear["s02-tbilisi-timed"] = "Tbilisi in one day: 1 hour 55 minutes of sights took 4 hours 51 minutes"
    clear["s03-narikala-view"] = "Narikala Fortress is closed, but the view over Tbilisi is still open"
    clear["s10-cave-exit"] = "Prometheus Cave: you come out somewhere else, not where you went in"
    clear["s13-antalya-museum"] = "The Antalya Museum building is gone, but it still has a ticket price"
    clear["s14-balloon-days"] = "Cappadocia balloons flew on only 8 days in the whole of February 2026 (a count of days, not the date February 8)"
    clear["s18-ephesus-boy"] = "Ephesus: the skull called 'Cleopatra's half sister' was a boy's (half sister, older or younger not stated)"
    clear["s15-istanbul-pass"] = "The Istanbul MuseumPass costs $113: the famous sights that are not included"
    if ids: clear = {i: clear[i] for i in ids}
    for l in LANGS:
        out = gem(f"Write these YouTube video titles in natural {LANGS[l]}, the way a native travel channel would. Keep the meaning and every number; no new facts, no question that the original does not ask. Use the usual {LANGS[l]} names of the places; 'Georgia' is the country in the Caucasus; "
                  f"the Ephesus Terrace Houses are the ancient Roman hillside houses. Under 80 characters each. Answer with JSON {{id: title}}.\n{json.dumps(clear, ensure_ascii=False)}")
        for i in clear:
            f = T / f"{i}-youtube.json"
            if not f.exists() or not out.get(i) or len(out[i]) > 100: print("  kept", l, i); continue
            d = json.loads(f.read_text(encoding="utf-8")); d["text"][l]["title"] = out[i]; f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("titles", l)

def body(i, m):
    x = json.loads((T / f"{i}-youtube.json").read_text(encoding="utf-8"))["text"]; x["en"]["chapters"] = chapters(i)
    sn = {"title": m["title"], "description": describe(i, m, x["en"], x["en"]["end"])[:5000], "tags": m["tags"], "categoryId": "19", "defaultLanguage": "en", "defaultAudioLanguage": "en"}
    return sn, {l: {"title": x[l]["title"][:100], "description": describe(i, m, x[l], x[l]["end"])[:5000]} for l in LANGS}

def upload(ids):
    M = meta(); tok = Y.token()
    for i in ids or sorted(M, key=lambda k: M[k]["at"]):
        r = rec(); m = M[i]
        if r.get(i, {}).get("video"): print(i, "already uploaded", r[i]["video"]); continue
        f = VID / f"{i}.mp4"; sn, loc = body(i, m)
        b = {"snippet": sn, "localizations": loc, "status": {"privacyStatus": "private", "publishAt": m["at"], "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True, "license": "youtube"}}
        h = Y.call(tok, "POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status,localizations&notifySubscribers=false", json.dumps(b).encode(), "application/json; charset=UTF-8", raw=True)
        q = urllib.request.Request(h.headers["Location"], data=f.read_bytes(), method="PUT", headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"})
        try: v = json.load(urllib.request.urlopen(q, timeout=3600))
        except urllib.error.HTTPError as e: raise SystemExit(f"{i}: HTTP {e.code} {e.read().decode()[:400]}")
        r[i] = {"video": v["id"], "url": ("https://youtu.be/" if i.startswith("long") else "https://youtube.com/shorts/") + v["id"], "title": m["title"], "at": m["at"], "post": m["post"], "captions": []}; save(r)
        print("uploaded", i, v["id"], v["status"].get("privacyStatus"), v["status"].get("publishAt"), flush=True)
        th = VID / f"{i}-thumb.jpg"
        if th.exists():
            q = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={v['id']}", data=th.read_bytes(), method="POST", headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"})
            try: urllib.request.urlopen(q, timeout=120); print("  thumbnail set")
            except urllib.error.HTTPError as e: print(f"  thumbnail not set: HTTP {e.code} {e.read().decode()[:200]}")

def remeta(ids):
    M = meta(); r = rec(); tok = Y.token()
    for i in ids or r:
        sn, loc = body(i, M[i]); Y.call(tok, "PUT", f"{Y.API}/videos?part=snippet,localizations", json.dumps({"id": r[i]["video"], "snippet": sn, "localizations": loc}).encode()); r[i]["title"] = M[i]["title"]; save(r); print("updated", i)

def subs(ids):
    for i in ids or meta():
        f = VID / f"{i}.en.srt"; cues = [c.split("\n", 2) for c in f.read_text(encoding="utf-8").strip().split("\n\n")]; langs = list(LANGS) if i.startswith("long") else SUBS
        todo = [l for l in langs if not (VID / f"{i}.{l}.srt").exists()]
        for k in range(0, len(todo), 5):
            part = todo[k:k + 5]; lines = {str(n): c[2] for n, c in enumerate(cues)}
            out = gem("Translate these subtitle cues of a spoken travel video. Keep the numbering: every cue gets the part of the sentence that fits there, short and natural; keep numbers, prices and place names; 'Georgia' is the country. Answer with JSON {language code: {cue number: text}}.\n"
                      f"Languages: {json.dumps({l: LANGS[l] for l in part})}\nCues: {json.dumps(lines, ensure_ascii=False)}")
            for l in part:
                if set(out.get(l, {})) != set(lines): print(f"  {i} {l}: cue numbers differ, skipped"); continue
                (VID / f"{i}.{l}.srt").write_text("\n".join(f"{c[0]}\n{c[1]}\n{out[l][str(n)]}\n" for n, c in enumerate(cues)), encoding="utf-8")
        print("subtitles", i)

def captions(n, langs):
    r = rec(); tok = Y.token(); order = langs or ["en"] + list(LANGS)
    for l in order:
        for i in sorted(r, key=lambda k: r[k]["at"]):
            f = VID / f"{i}.{l}.srt"
            if n <= 0: return
            if l in r[i]["captions"] or not f.exists(): continue
            b = uuid.uuid4().hex
            d = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n" + json.dumps({"snippet": {"videoId": r[i]["video"], "language": l, "name": "", "isDraft": False}}) + f"\r\n--{b}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + f.read_bytes() + f"\r\n--{b}--\r\n".encode()
            Y.call(tok, "POST", "https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet", d, f"multipart/related; boundary={b}"); r[i]["captions"].append(l); save(r); n -= 1; print("captions", i, l, flush=True)

def status():
    r = rec(); tok = Y.token(); ids = [x["video"] for x in r.values()]; by = {}
    for k in range(0, len(ids), 50):
        for v in Y.call(tok, "GET", f"{Y.API}/videos?part=snippet,status,contentDetails,localizations,processingDetails&id={','.join(ids[k:k + 50])}")["items"]: by[v["id"]] = v
    for i, x in sorted(r.items(), key=lambda z: z[1]["at"]):
        v = by.get(x["video"])
        if not v: print(i, x["video"], "MISSING"); continue
        s = v["status"]; print(f"{i:24} {x['video']} {s['privacyStatus']:8} {s.get('publishAt', '-')} {s['uploadStatus']:9} {v['contentDetails']['duration']:8} {v['contentDetails']['definition']} synthetic={s.get('containsSyntheticMedia')} loc={len(v.get('localizations', {}))} captions={','.join(x['captions']) or '-'} | {v['snippet']['title']}")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "--translate": translate(a[1:])
    elif a[0] == "--titles": titles(a[1:])
    elif a[0] == "--subs": subs(a[1:])
    elif a[0] == "--upload": upload(a[1:])
    elif a[0] == "--captions": captions(int(a[1]), a[2:])
    elif a[0] == "--meta": remeta(a[1:])
    else: status()
