#!/usr/bin/env python3
"""Translate, upload and schedule the deal videos (shorts/deals/meta.json) on the Prof H Lab channel.

  python scripts/deal_upload.py --translate | --upload [id ...] | --meta [id ...] | --status

travel_upload.py does the work; this file points it at shorts/deals and writes the description. IDs go to shorts/deals-ids.json,
so the daily routine never picks these videos up. Videos stay in .local/deals/video."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import travel_upload as U
U.T = U.ROOT / "shorts" / "deals"; U.VID = U.ROOT / ".local" / "deals" / "video"; U.REC = U.ROOT / "shorts" / "deals-ids.json"
END = ("We compared published prices and reviews; we did not use the products. Prices change: check before you buy. "
       "The narration is a synthetic AI voice (Google Gemini), and the music is made by our own script.")
KEYS = ("title", "about", "guide", "facts", "chapters", "disclosure", "end")

def chapters(i):
    f = U.VID / f"{i}.info.json"
    if "long" not in i or not f.exists(): return ""
    return "\n".join(f"{int(t) // 60}:{int(t) % 60:02d} {n}" for t, n in json.loads(f.read_text(encoding="utf-8"))["chapters"])

def describe(i, m, x, end):
    long = "long" in i; prof = "\n".join(m["links"])
    guide = f"{x['guide']}\n{m['guide']}"; top = [prof, guide] if long else [guide, prof]
    parts = top + [x["disclosure"], x["about"], x["facts"], x.get("chapters", ""), end, m["credits"], m["hashtags"] + ("" if long else " #Shorts")]
    return "\n\n".join(p for p in parts if p)

def translate(ids):
    M = U.meta()
    for i in ids or M:
        m = M[i]; en = {"title": m["title"], "about": m["about"], "guide": "All prices, sources and model numbers:", "facts": m["facts"], "chapters": chapters(i), "disclosure": m["disclosure"], "end": END}
        out = U.gem("Translate this YouTube title and description into each language below for people shopping in US stores. Keep every number, price in US dollars, date, model number, brand and store name exactly; keep line breaks and the timestamps "
                    "at the start of chapter lines; titles natural and under 90 characters; no new facts; an empty value stays empty. The ad disclosure must stay clear and complete. Answer with JSON {language code: {the same keys}}.\n"
                    f"Languages: {json.dumps(U.LANGS)}\nText: {json.dumps(en, ensure_ascii=False)}")
        bad = [l for l in U.LANGS if l not in out or any(k not in out[l] for k in KEYS) or len(out[l]["title"]) > 100]
        if bad: raise SystemExit(f"{i}: incomplete translation {bad}")
        (U.T / f"{i}-youtube.json").write_text(json.dumps({"id": i, "text": {"en": en, **{l: out[l] for l in U.LANGS}}}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("translated", i, "|", out["ko"]["title"])

_body = U.body
def body(i, m):
    sn, loc = _body(i, m); sn["categoryId"] = "26"; return sn, loc      # Howto & Style
U.chapters, U.describe, U.body = chapters, describe, body
U.meta = lambda: {i: {**m, "post": m["guide"]} for i, m in json.loads((U.T / "meta.json").read_text(encoding="utf-8")).items()}

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    {"--translate": translate, "--upload": U.upload, "--meta": U.remeta, "--status": lambda _: U.status()}[a[0]](a[1:])
