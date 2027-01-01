#!/usr/bin/env python3
"""Photo covers (owner, December 31, 2026: real photos only; never a drawing, render, name tile or AI-made picture).

  python3 scripts/photo_cover.py posts/<dir>     # images/cover.jpg, pin.png, thumb.jpg, thumb.svg + brand/real-covers.json

The picture comes from cover.json's "cover_photo" when set:
  {"file": "brand/photos/topic-<slug>.jpg",      # repo path, or a path inside the post folder for our own photo
   "kind": "own" | "licensed" | "brand",
   "subject": "product" | "topic",               # topic = an openly licensed photo of the subject, not the reviewed product
   "credit": "Jane Doe / StockSnap, CC0", "source": "https://…", "terms": "https://…",
   "focus": [0.5, 0.5]}                          # optional: the point the crop keeps, as fractions of width and height
else the hero card's photo, else the first card with a photo cleared for social use (product_photos.py). With no such photo
the build stops: find an openly licensed photo first (daily/README.md section 0, "Images"). Photos the owner approved
without a confirmed permission are for post bodies only and are never picked here, with one exception: the five guides in
OWNER_COVERS (the owner's decision card, January 1, 2027 15:29 KST: the maker's official photo as the cover). There
"cover_photo" carries "permission": "owner-approved 2027-01-01, permission not confirmed" and "pin_photo" keeps the
openly licensed topic photo for the Pinterest pin, which the approval does not cover.

The cover carries no title (the theme prints it beside the picture and crops from the center), only a small credit line."""
import base64, hashlib, html, io, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import product_photos
REAL = ROOT / "brand" / "real-covers.json"
NAVY, GREEN = (27, 42, 65), (20, 108, 67)
FONTS = {False: ("arial.ttf", "DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"),
         True: ("arialbd.ttf", "DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf")}


OWNER_COVERS = {      # the owner approved exactly these five; adding one needs the owner's own approval
    "2026-10-furhaven-orthopedic-dog-bed",                                  # Furhaven
    "2026-12-bissell-little-green-vs-hoover-cleanslate-vs-spotclean-pro",   # Hoover CleanSlate Pet
    "2026-12-winter-wiper-blades-how-long-they-last",                       # PIAA
    "2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost",          # Pelonis
    "2026-10-o-cedar-easywring-spin-mop"}                                   # O-Cedar


class NoRealPhoto(SystemExit):
    pass


def font(size, bold=False):
    from PIL import ImageFont
    for f in FONTS[bold]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def pick(d, key="cover_photo"):
    """The photo for the cover (key="pin_photo": for the pin): (dict, path). Raises NoRealPhoto when the post has none we may use."""
    d = pathlib.Path(d)
    cfg = json.loads((d / "cover.json").read_text(encoding="utf-8")) if (d / "cover.json").exists() else {}
    cards = json.loads((d / "cards.json").read_text(encoding="utf-8"))["cards"] if (d / "cards.json").exists() else []
    p = cfg.get(key) or cfg.get("cover_photo")
    if p:
        f = ROOT / p["file"] if p["file"].startswith("brand/") else d / p["file"]
        if not f.exists():
            raise NoRealPhoto(f"NO REAL PHOTO for {d.name}: cover_photo file {p['file']} does not exist")
        if p.get("kind") not in ("own", "licensed", "brand") or p.get("subject") not in ("product", "topic") or \
                (p["kind"] != "own" and not all(p.get(k) for k in ("credit", "source", "terms"))):
            raise NoRealPhoto(f"NO REAL PHOTO for {d.name}: cover_photo needs kind, subject, credit, source and terms")
        unconfirmed = "not confirmed" in str(p.get("permission", ""))
        if unconfirmed and not p.get("ai") and key == "cover_photo" and d.name in OWNER_COVERS and cfg.get("pin_photo"):
            return p, f
        if p.get("ai") or unconfirmed:
            raise NoRealPhoto(f"NO REAL PHOTO for {d.name}: AI-made pictures and photos without a confirmed permission are not allowed on covers")
        return p, f
    hero = [c for c in cards if c["id"] == cfg.get("hero")]
    for c in hero + [c for c in cards if c not in hero]:
        q = product_photos.photo(d, c, "social")
        if q:
            return {**q, "subject": "product", "card": c["id"]}, product_photos.path(d, q)
    raise NoRealPhoto(f"NO REAL PHOTO for {d.name}: no card has a photo cleared for social use and cover.json has no cover_photo. "
                      "Find an openly licensed photo (Commons CC0/BY/BY-SA, StockSnap CC0), save it as brand/photos/topic-<slug>.jpg and add cover_photo. Never draw one.")


def credit(p):
    if p.get("kind") == "own":
        return "Our photo"
    c = p["credit"].strip()
    return c if c.lower().startswith("photo:") else f"Photo: {c}"


def crop(im, w, h, focus=None, whole=False):
    """The photo filling w x h. A cut-out on a plain light background is fitted whole on that background instead of cropped.
    whole=True (product photos): when the crop would cut away more than a quarter of the height, the whole photo stands on
    a blurred copy of itself, so the product is never cut in half. A focus point forces the crop."""
    from PIL import Image, ImageFilter, ImageStat
    im = im.convert("RGB")
    W, H = im.size
    edges = [im.crop(b).resize((40, 8)) for b in ((0, 0, W, max(1, H // 40)), (0, H - max(1, H // 40), W, H), (0, 0, max(1, W // 40), H), (W - max(1, W // 40), 0, W, H))]
    st = [ImageStat.Stat(e) for e in edges]
    if not focus and all(min(s.mean) > 236 and max(s.stddev) < 9 for s in st):
        bg = tuple(int(sum(s.mean[i] for s in st) / 4) for i in range(3))
        k = min(w * 0.94 / W, h * 0.94 / H)
        out = Image.new("RGB", (w, h), bg); t = im.resize((round(W * k), round(H * k)), Image.LANCZOS)
        out.paste(t, ((w - t.width) // 2, (h - t.height) // 2)); return out
    if whole and not focus and (h / w) / (H / W) < 0.75:
        back = crop(im, w // 8, h // 8, (0.5, 0.5)).filter(ImageFilter.GaussianBlur(9)).resize((w, h), Image.BICUBIC)
        back.paste(im.resize((round(W * h / H), h), Image.LANCZOS), ((w - round(W * h / H)) // 2, 0)); return back
    fx, fy = focus or (0.5, 0.5)
    k = max(w / W, h / H); cw, ch = min(w / k, W), min(h / k, H)
    x = min(max(fx * W - cw / 2, 0), W - cw); y = min(max(fy * H - ch / 2, 0), H - ch)
    return im.resize((w, h), Image.LANCZOS, box=(x, y, min(x + cw, W), min(y + ch, H)))


def strip(im, text, size):
    """The small credit line on a dark band at the bottom, one or two lines."""
    from PIL import Image, ImageDraw
    f, w = font(size), im.width
    m = ImageDraw.Draw(im)
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if m.textlength(t, font=f) > w - 2 * size and cur:
            lines.append(cur); cur = word
        else:
            cur = t
    lines.append(cur); lh = int(size * 1.35); bh = lh * len(lines) + size // 2
    band = Image.new("RGBA", (w, bh), (12, 18, 30, 150))
    out = im.convert("RGBA"); out.alpha_composite(band, (0, im.height - bh)); d = ImageDraw.Draw(out)
    for i, l in enumerate(lines):
        d.text((size, im.height - bh + size // 4 + i * lh), l, font=f, fill=(255, 255, 255, 235))
    return out.convert("RGB")


def pin(im, cfg, line, focus):
    """1000x1500: the photo edge to edge on top, the title as plain text below it."""
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (1000, 1500), (255, 255, 255))
    out.paste(strip(crop(im, 1000, 960, focus), line, 17), (0, 0)); d = ImageDraw.Draw(out)
    f, words, lines, cur = font(74, True), " ".join(cfg.get("title", [])).split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > 880 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur); lines = lines[:4]
    y = 960 + (430 - len(lines) * 88) // 2 + 10
    for l in lines:
        d.text((60, y), l, font=f, fill=NAVY); y += 88
    d.text((60, 1430), "Verdict Picks  ·  acts39.blogspot.com", font=font(30, True), fill=GREEN)
    return out


def jpeg(im, f, q=84):
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
    f.write_bytes(b.getvalue()); return b.getvalue()


def register(entries):
    """brand/real-covers.json: the live theme shows a cover only for posts listed here. entries = [(repo path, entry), …]"""
    reg = json.loads(REAL.read_text(encoding="utf-8")) if REAL.exists() else {"covers": {}}
    reg.setdefault("covers", {}).update(entries)
    reg["covers"] = dict(sorted(reg["covers"].items()))
    REAL.write_bytes((json.dumps(reg, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


def write(d):
    from PIL import Image
    d = pathlib.Path(d); p, f = pick(d)
    cfg = json.loads((d / "cover.json").read_text(encoding="utf-8")) if (d / "cover.json").exists() else {}
    im = Image.open(f); im.load(); im = im.convert("RGB"); out = d / "images"; out.mkdir(exist_ok=True)
    focus = p.get("focus") or cfg.get("cover_focus")
    line = credit(p) + (". Topic photo, not a product in this guide" if p["subject"] == "topic" else "")
    data = jpeg(strip(crop(im, 1200, 630, focus, p["subject"] == "product"), line, 15), out / "cover.jpg")
    th = crop(im, 600, 400, focus, p["subject"] == "product"); jpeg(th, out / "thumb.jpg", 82)
    b = io.BytesIO(); th.resize((480, 320), Image.LANCZOS).save(b, "JPEG", quality=78, optimize=True)
    # older live posts link thumb.svg: the same photo inside an SVG wrapper, so they show it without being republished
    (out / "thumb.svg").write_bytes(('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><image width="600" height="400" href="data:image/jpeg;base64,'
                                     + base64.b64encode(b.getvalue()).decode() + '"/></svg>\n').encode())
    if cfg.get("pin_photo"):
        p2, f2 = pick(d, "pin_photo"); im = Image.open(f2).convert("RGB"); focus = p2.get("focus") or cfg.get("cover_focus")
        line = credit(p2) + (". Topic photo, not a product in this guide" if p2["subject"] == "topic" else "")
    pin(im, cfg, line, focus).quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(out / "pin.png", optimize=True)
    for old in ("cover.svg", "cover.png", "pin.svg", "thumb.png"):      # the drawn versions
        (out / old).unlink(missing_ok=True)
    print(f"photo cover {d.name}: {p['subject']}, {credit(p)[:80]}", flush=True)
    return d.resolve().relative_to(ROOT).as_posix(), {"v": hashlib.sha1(data).hexdigest()[:8], "credit": credit(p), "subject": p["subject"]}


def main(dirs):
    """Several posts at once; the shared list is written once, at the end."""
    if len(dirs) == 1:
        done = [write(dirs[0])]
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(4) as ex:
            done = list(ex.map(write, dirs))
    register(done)


if __name__ == "__main__":
    main(sys.argv[1:])
