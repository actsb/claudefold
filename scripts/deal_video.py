#!/usr/bin/env python3
"""Render the deal videos (shorts/deals/<id>.json) with travel_video.py's engine.

  python scripts/deal_video.py shorts/deals/<id>.json [--novoice] [--preview]    # --preview: 3 frames a second, for the contact sheet only
  python scripts/deal_video.py --thumb shorts/deals/<id>.json     # 1280x720 thumbnail from the spec's "thumb"

Same spec as travel_video.py, with these differences:
  * photos come from brand/photos and only those cleared for social use (a card's photo with "social", or a topic photo listed
    in CREDIT below). The whole photo is shown, never cropped, with its credit under it. No drawings of products.
  * no photo for a product: leave "img" out and use a card; the backdrop is plain.
  * fonts fall back to Inter on Linux. Videos go to .local/deals/video (not committed).
"""
import json, pathlib, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import travel_video as T, toon_voice as V
ROOT = T.ROOT; T.OUT = ROOT / ".local" / "deals" / "video"; PH = ROOT / "brand" / "photos"
V.VOICES["travel"] = ("Charon", "a friendly, straight-talking shopping adviser speaking to one friend, brisk and warm, with clear American English")
CREDIT = {      # every photo here is openly licensed for reuse in a video, with the credit shown
    "apple-airpods-pro-3": "Photo: Burkhard Mücke, CC BY-SA 4.0", "kitchenaid-artisan-5-quart-tilt-head": "Photo: BenFrantzDale, CC BY-SA 2.0 (another color)",
    "owala-freesip": "Photo: Dirt Smurf, CC0 (32 oz shown)", "levoit-core-300": "Photo: Home Air Quality Guides, CC BY-SA 2.0"}
TOPIC = json.loads((ROOT / "shorts" / "deals" / "photo-credits.json").read_text(encoding="utf-8")) if (ROOT / "shorts" / "deals" / "photo-credits.json").exists() else {}
_win = pathlib.Path("C:/Windows/Fonts").exists(); _F = {}; _font = T.font
def font(size, kind="big"):
    if _win: return _font(size, kind)
    k = (size, kind)
    if k not in _F: _F[k] = ImageFont.truetype("/usr/share/fonts/opentype/inter/" + {"big": "InterDisplay-Bold.otf", "bold": "Inter-SemiBold.otf", "reg": "Inter-Regular.otf"}[kind], size)
    return _F[k]
T.font = font
CUR = {"long": False}
_canvas = T.Canvas.__init__
def canvas(s, fmt): _canvas(s, fmt); CUR["long"] = s.long; s.shade = np.ones_like(s.shade)
T.Canvas.__init__ = canvas

def stage(name):
    """The whole photo on a plain backdrop, credit under it: RGB image of the frame's size times 1.1 (room for a slow zoom)."""
    L = CUR["long"]; W, H = (1920, 1080) if L else (1080, 1920); im = Image.new("RGB", (W, H), T.NAVY)
    if name == "plain": return Image.new("RGB", (W, H), tuple(int(c / .55) for c in T.NAVY))   # the engine darkens a card's backdrop to 55%
    ph = Image.open(PH / f"{name}.jpg").convert("RGB"); cr = CREDIT.get(name) or TOPIC.get(name)
    if not cr: raise SystemExit(f"{name}: no credit recorded, so not cleared for video")
    x0, y0, x1, y1 = (930, 150, 1810, 860) if L else (90, 620, 950, 1235)
    k = min((x1 - x0) / ph.width, (y1 - y0) / ph.height); ph = ph.resize((int(ph.width * k), int(ph.height * k)), Image.LANCZOS)
    x, y = (x0 + x1 - ph.width) // 2, (y0 + y1 - ph.height) // 2; d = ImageDraw.Draw(im)
    d.rectangle((x - 10, y - 10, x + ph.width + 9, y + ph.height + 9), fill=T.WHITE); im.paste(ph, (x, y))
    d.text((x - 8, y + ph.height + 18), cr, font=font(24, "reg"), fill=(190, 200, 214)); return im

def load(name):
    im = stage(name.split("@")[0]); im = im.resize((int(im.width * 1.1), int(im.height * 1.1)), Image.LANCZOS)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR), None
T.load = load
T.prescale = lambda img, C: img
def rects(shape, C, move, foc):
    h, w = shape[:2]; a, b = (w / 2, h / 2, w / C.W), (w / 2, h / 2, w / C.W * .965); return (b, a) if move == "out" else (a, b)
T.rects = rects
_big = T.big_img
def big_img(text, C, hl=""):
    if not C.long: return _big(text, C, hl)
    W, size = 800, 96; f = font(size); d = ImageDraw.Draw(Image.new("L", (8, 8))); lines = T.wrap(d, text, f, W - 40); lh = 122
    im = Image.new("RGBA", (W, lh * len(lines) + 30)); d = ImageDraw.Draw(im); hs = {h.strip(".,!?").lower() for h in hl.split()}
    for i, ln in enumerate(lines):
        x = 20
        for wd in ln.split(): d.text((x, 10 + i * lh + lh / 2), wd, font=f, fill=T.GOLD if wd.strip(".,!?").lower() in hs else T.WHITE, anchor="lm"); x += d.textlength(wd + " ", font=f)
    return np.array(im)
T.big_img = big_img

def thumb(f):
    sp = json.loads(pathlib.Path(f).read_text(encoding="utf-8")); t = sp["thumb"]; W, H = 1280, 720; im = Image.new("RGB", (W, H), T.NAVY); d = ImageDraw.Draw(im)
    x = 700; n = len(t["img"]); h = (H - 60 - 20 * (n - 1)) // n
    for i, nm in enumerate(t["img"]):
        ph = Image.open(PH / f"{nm}.jpg").convert("RGB"); k = min(540 / ph.width, h / ph.height); ph = ph.resize((int(ph.width * k), int(ph.height * k)), Image.LANCZOS)
        px, py = x + (540 - ph.width) // 2, 30 + i * (h + 20) + (h - ph.height) // 2; d.rectangle((px - 6, py - 6, px + ph.width + 5, py + ph.height + 5), fill=T.WHITE); im.paste(ph, (px, py))
    y = (H - 150 * len(t["lines"])) / 2
    for ln, c in t["lines"]:
        s = 150
        while d.textlength(ln, font=font(s)) > 620: s -= 4
        d.text((40, y + 75), ln, font=font(s), fill=T.GOLD if c else T.WHITE, anchor="lm"); y += 150
    T.OUT.mkdir(parents=True, exist_ok=True); im.save(T.OUT / f"{sp['id']}-thumb.jpg", quality=92); print("thumbnail", sp["id"])

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "--thumb": thumb(a[1])
    else:
        if "--preview" in a: T.FPS = 3
        T.build(a[0], "--novoice" not in a)
