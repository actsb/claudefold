#!/usr/bin/env python3
"""Real product photos instead of drawn renders (daily/README.md section 0, "Images"; daily/image-plan-2026-10-23.md).

A card in cards.json may carry a photo we are allowed to publish:
  "photo": {"file": "brand/photos/<slug>.jpg",          # the shared library (repo path), or images/photos/<id>.jpg in the post
            "kind": "own" | "brand",                      # our own photo, or the maker's press/media-kit photo
            "credit": "Instant Brands press kit",         # shown on the picture and in the post's image credits
            "source": "https://…",                        # the page the file came from (brand only)
            "terms": "https://…",                         # the page whose terms allow editorial use (brand only)
            "uses": ["web"] | ["web", "social"],          # social = covers and Pinterest pins (own photos: always)
            "checked": "2026-10-23"}
Amazon product images are never downloaded, stored, cropped or hosted here (Associates Program Policies, IP License 2(h)
and Participation Requirement 6(a)); once the Creators API opens they may be shown only as live API links (the plan's
phase 2). When a product has no allowed photo, its card shows no picture at all: no drawing, no name tile
(owner, December 31, 2026).

  python3 scripts/product_photos.py posts/<dir>     # shrink photos to 1400 px, strip metadata, report what is missing
"""
import html, json, pathlib, sys

PAGES = "https://actsb.github.io/claudefold/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
NAVY = "#1B2A41"
FONT = "-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif"


def esc(s):
    return html.escape(str(s), quote=True)


def path(d, p):
    """A photo file: repo-relative when it starts with brand/ (the shared library), else inside the post folder."""
    return ROOT / p["file"] if p["file"].startswith("brand/") else pathlib.Path(d) / p["file"]


def photo(d, c, use="web"):
    """The card's photo dict when the file exists and the use is allowed, else None."""
    p = c.get("photo")
    if not isinstance(p, dict) or not p.get("file"):
        return None
    if not path(d, p).exists():
        return None
    if p.get("kind") == "own":
        return p
    if p.get("kind") == "brand" and use in p.get("uses", []) and p.get("credit") and p.get("terms"):
        return p
    return None


def url(d, p):
    return PAGES + path(d, p).resolve().relative_to(ROOT).as_posix()


def credit_text(p):
    """ "Our photo", "Photo: EcoFlow press kit", or a Creative Commons credit as written ("Photo: Jane Doe, CC BY-SA 4.0, ...")."""
    if p.get("kind") == "own":
        return "Our photo"
    c = p["credit"]
    return c if c.lower().startswith("photo:") else f"Photo: {c}"


def credit_svg(text):
    """The credit under the picture: beside the name when short, on its own line below it when long (Creative Commons credits)."""
    text = text.replace(", Wikimedia Commons", " / Wikimedia Commons")
    if len(text) <= 34:
        return f'<text x="578" y="382" text-anchor="end" font-size="11" fill="#8a8a8a">{esc(text)}</text>'
    return f'<text x="578" y="397" text-anchor="end" font-size="10" fill="#8a8a8a">{esc(text[:110])}</text>'


def size(d, p):
    from PIL import Image
    with Image.open(path(d, p)) as im:
        return im.size


def figure(d, c, p):
    """The photo whole on white, with its credit below. Plain <img>: search engines and screen readers read it."""
    w, h = size(d, p)
    return (f'<img src="{esc(url(d, p))}" alt="{esc(c["name"])}" width="{w}" height="{h}" loading="lazy" '
            'style="display:block;width:100%;height:auto;max-height:320px;object-fit:contain;background:#fff;border-radius:10px;">'
            f'<div class="vp-credit" style="font-size:11px;line-height:1.4;color:#767676;margin-top:4px;text-align:right;">{esc(credit_text(p))}</div>')


def thumb(d, c):
    """The photo for a small link card, or "" (the card then shows no picture box)."""
    p = photo(d, c)
    if not p:
        return ""
    w, h = size(d, p)
    return (f'<img src="{esc(url(d, p))}" alt="" width="{w}" height="{h}" loading="lazy" style="display:block;width:100%;height:100%;'
            'object-fit:contain;border:0;margin:0;padding:0;box-shadow:none;border-radius:0;background:#fff;">')


def image_credits(d, cards):
    """The line for the post's footer: every brand photo's credit, linked to its source."""
    seen, out = set(), []
    for c in cards:
        p = photo(d, c)
        if p and p.get("kind") == "brand" and p["credit"] not in seen:
            seen.add(p["credit"])
            label = p["credit"][6:].strip() if p["credit"].lower().startswith("photo:") else p["credit"]
            lic = (f' (<a href="{esc(p["terms"])}" rel="nofollow noopener" target="_blank">license</a>)'
                   if "creativecommons.org" in (p.get("terms") or "") else "")
            out.append(f'<a href="{esc(p.get("source") or p["terms"])}" rel="nofollow noopener" target="_blank">{esc(label)}</a>{lic}')
    return ("Image credits: product photos from " + "; ".join(out) + ". Creative Commons photos are used under the licenses named. The other photos are the makers' own press photos; all rights stay with them.") if out else ""


def main(post_dir):
    """Shrink every photo to at most 1400 px on its long side and drop its metadata; list cards without an allowed photo."""
    from PIL import Image
    d = pathlib.Path(post_dir)
    spec = json.loads((d / "cards.json").read_text(encoding="utf-8"))
    cards, renamed = spec["cards"], False
    for c in cards:
        p = c.get("photo")
        f = path(d, p) if isinstance(p, dict) and p.get("file") else None
        if f and f.exists():
            im = Image.open(f); im.load()
            if max(im.size) > 1400 or im.info.get("exif") or f.suffix.lower() not in (".jpg", ".jpeg"):
                im = im.convert("RGB"); im.thumbnail((1400, 1400))
                out = f.with_suffix(".jpg"); im.save(out, "JPEG", quality=85, optimize=True)
                if out != f:
                    f.unlink(); p["file"] = (out.relative_to(ROOT) if p["file"].startswith("brand/") else out.relative_to(d)).as_posix(); renamed = True
        status = "ok" if photo(d, c) else ("photo listed but not usable (file, credit, terms or uses missing)" if p else "no photo: the card shows no picture")
        print(f"  {c['id']}: {status}")
    if renamed:
        (d / "cards.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
