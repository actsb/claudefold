#!/usr/bin/env python3
"""Subtitles of the travel videos in 11 languages (choice and sources: research/travel-2026-12/subtitle-languages.md).

  python scripts/travel_subs.py --merge                    # sentence-length English cues from the spoken timings -> shorts/travel/subs/<id>.en.srt
  python scripts/travel_subs.py --translate [lang ...]     # translate them -> shorts/travel/subs/<id>.<lang>.srt (skips files that exist)
  python scripts/travel_subs.py --check                    # cue counts, times, length, reading speed, figures
  python scripts/travel_subs.py --titles [lang ...]        # titles and descriptions in languages that shorts/travel/<id>-youtube.json lacks
  python scripts/travel_subs.py --plan                     # what is still missing, from the record (no quota)
  python scripts/travel_subs.py --status [id ...]          # ask YouTube which caption tracks a video has (50 units each)
  python scripts/travel_subs.py --upload N                 # add up to N missing tracks (400 units each), the video that goes public next first

Used only for the travel videos: youtube_localize.py and the daily routine keep their own languages.
The picture already carries short English captions; a translated track needs whole sentences, so cues are merged first.
"""
import json, pathlib, re, sys, urllib.error, urllib.request, uuid
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import travel_upload as T
VID, SRC = T.VID, T.T; OUT = SRC / "subs"; COST = 400
LANGS = {"es": ("Latin American Spanish", "Neutral for Mexico, Colombia, Argentina and Spain; 'ustedes', not 'vosotros'; tú for one viewer; a point as the decimal mark."),
         "pt": ("Brazilian Portuguese", "você; a comma as the decimal mark."),
         "fr": ("French", "Must also read well in Africa and Canada; vous; a comma as the decimal mark."),
         "de": ("German", "du; a comma as the decimal mark."),
         "ar": ("Modern Standard Arabic", "Simple, warm standard Arabic that works from Morocco to the Gulf; Western digits (0-9)."),
         "ru": ("Russian", "вы in lower case; a comma as the decimal mark; write 'Грузия' and 'в Турции', 'в Грузии'."),
         "id": ("Indonesian", "kamu; a comma as the decimal mark."),
         "tr": ("Turkish", "sen; a comma as the decimal mark; the Turkish names of the Turkish places."),
         "it": ("Italian", "tu; a comma as the decimal mark."),
         "hi": ("Hindi", "Everyday spoken Hindi in Devanagari with the common English travel words; आप; Western digits (0-9).")}

def ids(): return sorted(T.meta(), key=lambda i: T.meta()[i]["at"])
def ts(s): s = round(s * 1000); return f"{s // 3600000:02d}:{s // 60000 % 60:02d}:{s // 1000 % 60:02d},{s % 1000:03d}"
def sec(t): h, m, s = t.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def read(f):
    out = []
    for c in f.read_text(encoding="utf-8").strip().split("\n\n"):
        n, t, x = c.split("\n", 2); a, b = t.split(" --> "); out.append((sec(a), sec(b), x))
    return out
def write(f, cues): f.parent.mkdir(parents=True, exist_ok=True); f.write_text("\n".join(f"{n}\n{ts(a)} --> {ts(b)}\n{x}\n" for n, (a, b, x) in enumerate(cues, 1)), encoding="utf-8", newline="\n")

def merge():
    for i in ids():
        out = []; cur = []
        src = read(VID / f"{i}.en.srt")
        def flush():
            if cur: out.append((cur[0][0], cur[-1][1], " ".join(c[2] for c in cur))); cur.clear()
        for k, c in enumerate(src):
            cur.append(c); dur = c[1] - cur[0][0]; txt = " ".join(x[2] for x in cur); nxt = src[k + 1] if k + 1 < len(src) else None
            if re.search(r"[.?!:][\"”']?$", c[2]):
                if dur >= 1.6 or not nxt or (nxt and nxt[0] - c[1] > .2): flush()
            elif re.search(r"[,;]$", c[2]) and dur >= 2.6: flush()
            elif dur >= 4.6 or len(txt) > 76: flush()
        flush()
        # a short leftover joins the cue before it
        fix = []
        for a, b, x in out:
            if fix and b - a < 1.1 and b - fix[-1][0] <= 6.5: fix[-1] = (fix[-1][0], b, fix[-1][2] + " " + x)
            else: fix.append((a, b, x))
        for k in range(len(fix) - 1):   # hold each line until just before the next one, up to one second
            a, b, x = fix[k]; fix[k] = (a, min(fix[k + 1][0] - .04, b + 1.0) if fix[k + 1][0] - .04 > b else b, x)
        write(OUT / f"{i}.en.srt", fix); print(i, len(src), "->", len(fix), f"max {max(b - a for a, b, _ in fix):.1f} s")

RULES = ("You subtitle travel videos for native speakers of {name}. Translate the numbered English cues of each video into natural spoken {name}, the way a native travel channel would say it.\n"
         "Rules: every cue number gets its part of the sentence, in an order that reads naturally in {name} across the cues; do not leave a cue empty; about the same length as the English or shorter, at most 84 characters (42 for Chinese, Japanese or Korean); "
         "numbers the way good subtitles in {name} write them: digits for prices, measurements, years, clock times, minutes and anything above ten (eleven thousand six hundred dollars = $11,600 in the usual local form); words for small everyday numbers, ordinals and pronouns ('one was turquoise', 'two rivers', 'day three', 'the first climb', 'a fourth museum'), never a bare 1 for 'one'; "
         "keep every number, price, currency, duration and negation exactly, and do not turn minutes into hours or cents into other units; give miles, feet, inches and Fahrenheit in round metric units instead, which your viewers use (96 inches = about 240 cm, 30 inches = 75 cm, 300 miles = about 480 km, 308 miles = almost 500 km, 130 feet = 40 m), without the American unit; "
         "use the established {name} names of places, if none exists keep the English spelling or the usual transcription; 'Georgia' is the country in the Caucasus; informal, friendly, not slang; gender-neutral for the speaker and the viewer where the language allows; no new facts, no comments. {extra}\n"
         "'place' and 'cards' show what is on the screen, for context only. Answer with JSON {{video id: {{cue number: text}}}}.\n")

def context(i):
    d = json.loads((SRC / f"{i}.json").read_text(encoding="utf-8")); return {"title": T.meta()[i]["title"], "cards": [json.dumps(s["card"], ensure_ascii=False) for s in d["shots"] if s.get("card")]}

def translate(langs):
    for l in langs or LANGS:
        name, extra = LANGS[l]; todo = [i for i in ids() if not (OUT / f"{i}.{l}.srt").exists()]
        groups = [[i] for i in todo if i.startswith("long")]; s = [i for i in todo if not i.startswith("long")]; groups += [s[k:k + 6] for k in range(0, len(s), 6)]
        for g in groups:
            src = {i: read(OUT / f"{i}.en.srt") for i in g}
            q = {i: {**context(i), "cues": {str(n): c[2] for n, c in enumerate(src[i], 1)}} for i in g}
            for attempt in range(3):
                r = T.gem(RULES.format(name=name, extra=extra) + json.dumps(q, ensure_ascii=False)); r = r if isinstance(r, dict) else {}; r = {k: v for k, v in r.items() if isinstance(v, dict)}
                bad = [i for i in g if set(r.get(i, {})) != set(q[i]["cues"]) or any(not str(v).strip() for v in r[i].values())]
                for i in g:
                    if i not in bad and not (OUT / f"{i}.{l}.srt").exists(): write(OUT / f"{i}.{l}.srt", [(a, b, str(r[i][str(n)]).strip().replace("\n", " ")) for n, (a, b, _) in enumerate(src[i], 1)])
                if not bad: break
                g = bad; q = {i: q[i] for i in bad}
            print("subtitles", l, g if bad else "ok", "left out" if bad else "", flush=True)

def digits(x): return sorted(re.findall(r"\d+", re.sub(r"(?<=\d)[.,\s\u00a0\u202f٬](?=\d{3}\b)", "", x.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")))))
def check():
    n = 0
    for i in ids():
        en = read(OUT / f"{i}.en.srt"); base = None
        for l in ["en", *LANGS]:
            f = OUT / f"{i}.{l}.srt"
            if not f.exists(): print("missing", i, l); n += 1; continue
            c = read(f); wide = l in ("ja", "ko", "zh-Hans")
            if [x[:2] for x in c] != [x[:2] for x in en]: print("times differ", i, l); n += 1
            for k, (a, b, x) in enumerate(c, 1):
                if len(x) > (46 if wide else 95) or len(x) / (b - a) > (14 if wide else 27): print(f"long {i} {l} {k}: {len(x)} chars in {b - a:.1f} s: {x}"); n += 1
    print("findings:", n)

def titles(langs):
    M = T.meta(); clear = {i: M[i]["title"] for i in ids()}
    clear.update({"s02-tbilisi-timed": "Tbilisi in one day: 1 hour 55 minutes of sights took 4 hours 51 minutes", "s03-narikala-view": "Narikala Fortress is closed, but the view over Tbilisi is still open",
                  "s10-cave-exit": "Prometheus Cave: you come out somewhere else, not where you went in", "s13-antalya-museum": "The Antalya Museum building is gone, but it still has a ticket price",
                  "s14-balloon-days": "Cappadocia balloons flew on only 8 days in the whole of February 2026 (a count of days, not the date February 8)",
                  "s18-ephesus-boy": "Ephesus: the skull called 'Cleopatra's sister' was a boy's", "s15-istanbul-pass": "The Istanbul MuseumPass costs $113: the famous sights that are not included"})
    for l in langs or LANGS:
        name, extra = LANGS[l]; todo = [i for i in ids() if l not in json.loads((SRC / f"{i}-youtube.json").read_text(encoding="utf-8"))["text"]]
        for k in range(0, len(todo), 6):
            g = todo[k:k + 6]; D = {i: json.loads((SRC / f"{i}-youtube.json").read_text(encoding="utf-8")) for i in g}
            q = {i: {"title": clear[i], **{f: D[i]["text"]["en"].get(f, "") for f in ("about", "guide", "facts", "end")}, "chapters": T.chapters(i)} for i in g}
            r = T.gem(f"Translate these YouTube titles and descriptions into natural {name} for people planning a trip. Titles the way a native travel channel writes them, under 80 characters. Keep every number, price, currency amount, time, web address and the line breaks and timestamps of chapters exactly; "
                      f"'Georgia' is the country in the Caucasus; use the established {name} place names; no new facts. {extra} Answer with JSON {{video id: {{the same six keys}}}}.\n" + json.dumps(q, ensure_ascii=False))
            r = {k: v for k, v in r.items() if isinstance(v, dict)} if isinstance(r, dict) else {}
            for i in g:
                if set(r.get(i, {})) != set(q[i]) or len(r[i]["title"]) > 100: print("  left out", l, i); continue
                D[i]["text"][l] = r[i]; D[i]["languages"] = list(D[i]["text"]); (SRC / f"{i}-youtube.json").write_text(json.dumps(D[i], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("titles", l, len(todo), flush=True)

def status(x=None):
    """What YouTube really has (50 units a video). The record is corrected to match."""
    r = T.rec(); tok = T.Y.token(); want = ["en", *LANGS]; total = 0; todo = x or ids()
    for i in todo:
        h = sorted({c["snippet"]["language"] for c in T.Y.call(tok, "GET", f"{T.Y.API}/captions?part=snippet&videoId={r[i]['video']}")["items"] if c["snippet"]["trackKind"] != "asr"})
        r[i]["captions"] = h; T.save(r); miss = [l for l in want if l not in h]; total += len(want) - len(miss)
        print(f"{i:24} {r[i]['at']} {len(want) - len(miss):2}/{len(want)}", "missing " + " ".join(miss) if miss else "complete")
    print(f"{total} of {len(want) * len(todo)} tracks")

def plan():
    r = T.rec(); want = ["en", *LANGS]; left = 0
    for i in ids(): miss = [l for l in want if l not in r[i]["captions"]]; left += len(miss); print(f"{i:24} {r[i]['at']} {len(want) - len(miss):2}/{len(want)}")
    print(f"{left} tracks to go, {left * COST:,} units; {sum(bool(x.get('en_word_groups')) for x in r.values())} English tracks to replace (from the record, nothing asked)"); return left

def send(tok, method, part, head, f):
    """One caption track; None when the day's quota is used up."""
    b = uuid.uuid4().hex
    d = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n" + json.dumps(head) + f"\r\n--{b}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + f.read_bytes() + f"\r\n--{b}--\r\n".encode()
    q = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part={part}", data=d, method=method, headers={"Authorization": f"Bearer {tok}", "Content-Type": f"multipart/related; boundary={b}"})
    try: return json.load(urllib.request.urlopen(q, timeout=300))
    except urllib.error.HTTPError as e:
        m = e.read().decode()[:400]
        if e.code == 403 and "quota" in m.lower(): print("the day's quota is used up: the rest goes up after 17:00 Korea time"); return None
        sys.exit(f"captions: HTTP {e.code} {m}")

def upload(n):
    """Missing tracks first, in the order in which the videos go public; then the first English tracks are replaced by whole sentences."""
    r = T.rec(); tok = T.Y.token(); done = []; todo = [(i, l) for i in ids() for l in ["en", *LANGS] if l not in r[i]["captions"] and (OUT / f"{i}.{l}.srt").exists()]
    for i, l in todo[:n]:
        if not send(tok, "POST", "snippet", {"snippet": {"videoId": r[i]["video"], "language": l, "name": "", "isDraft": False}}, OUT / f"{i}.{l}.srt"): plan(); return
        r[i]["captions"].append(l); T.save(r); print("captions", i, l, flush=True); done += [i] if i not in done else []
    for i in [i for i in ids() if r[i].get("en_word_groups")][:max(0, n - len(todo))]:
        c = [c["id"] for c in T.Y.call(tok, "GET", f"{T.Y.API}/captions?part=snippet&videoId={r[i]['video']}")["items"] if c["snippet"]["language"] == "en" and c["snippet"]["trackKind"] != "asr"]
        if not c or not send(tok, "PUT", "id", {"id": c[0]}, OUT / f"{i}.en.srt"): break
        del r[i]["en_word_groups"]; T.save(r); print("English replaced", i, flush=True)
    if done: status(done)
    plan()

if __name__ == "__main__":
    a = sys.argv[1:]; w = a[0] if a else ""; x = a[1:]
    {"--merge": merge, "--translate": lambda: translate(x), "--check": check, "--titles": lambda: titles(x), "--status": lambda: status(x), "--plan": plan, "--upload": lambda: upload(int(x[0]) if x else 0)}.get(w, lambda: sys.exit(__doc__))()
