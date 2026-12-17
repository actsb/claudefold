#!/usr/bin/env python3
"""Build a travel post: posts/<slug>/src/post.txt -> posts/<slug>/post.html (and its diagrams in images/).

  python scripts/travel_post.py posts/<slug> [...]     # all travel posts when no folder is given
  python scripts/travel_post.py --preview ...          # photos from the local library instead of Blogger's storage

post.txt: "key: value" lines (title, desc, place, checked), a line "---", then light markup:
  first paragraph = the verdict;  ## H2;  ### H3;  - list;  | table | rows | (first row = header);  > note box
  !cover photo | alt                       the cover made by travel_cover() (photo with the title), kept in Blogger's storage
  !photo name | alt | caption              one of the owner's photos, kept in Blogger's storage (never in this repository)
  !fig name | alt | caption                a diagram drawn from src/<name>.json by travel_video.card()
  !video short|long id | title             a YouTube embed, left out until the id is known
  Q: question / A: answer                  the FAQ (also FAQPage data);  **bold**, [text](url)
Photo addresses come from brand/travel-photos.json (name -> Blogger address).
"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import author

ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = "https://acts39.blogspot.com"; PAGES = "https://actsb.github.io/claudefold"
PHOTOS = ROOT / "brand" / "travel-photos.json"; LOCAL = ROOT / ".local" / "travel" / "photos"; COVERS = ROOT / ".local" / "travel" / "covers"
STYLE = """<style>
.vp-post img{max-width:100%;height:auto}
.vp-post .vp-grid a{color:#1B2A41;font-weight:700}
@media (max-width:640px){
  .vp-post .vp-gridwrap{overflow:visible}
  .vp-post .vp-grid{min-width:0!important;display:block;border:0}
  .vp-post .vp-grid thead{display:none}
  .vp-post .vp-grid tbody,.vp-post .vp-grid tr{display:block}
  .vp-post .vp-grid tr{border:1px solid #ddd;border-radius:10px;margin:0 0 14px;overflow:hidden}
  .vp-post .vp-grid td{display:block;border:0!important;border-top:1px solid #eee!important;padding:9px 12px!important}
  .vp-post .vp-grid td:first-child{border-top:0!important;background:#1B2A41!important;color:#fff!important;font-size:1.05em}
  .vp-post .vp-grid td:first-child a{color:#fff}
  .vp-post .vp-grid td:empty{display:none}
  .vp-post .vp-grid td[data-col]:not(:first-child)::before{content:attr(data-col);display:block;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:#1E8E5A;margin-bottom:2px}
}
</style>"""

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\((\S+?)\)", lambda m: f'<a href="{html.escape(m[2])}"' + ('' if m[2].startswith(("/", "#")) else ' target="_blank" rel="noopener"') + f' style="color:#1B2A41;font-weight:600;">{m[1]}</a>', s)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

def plain(s): return re.sub(r"\*\*", "", re.sub(r"\[([^\]]+)\]\(\S+?\)", r"\1", s))

def photo_src(name, preview):
    if preview: return ((COVERS if name.startswith("cover-") else LOCAL) / f"{name}.jpg").as_uri()
    m = json.loads(PHOTOS.read_text(encoding="utf-8")) if PHOTOS.exists() else {}
    if name not in m: raise SystemExit(f"photo {name} has no Blogger address yet (brand/travel-photos.json)")
    return m[name]["url"]

def size(name):
    from PIL import Image
    with Image.open((COVERS if name.startswith("cover-") else LOCAL) / f"{name}.jpg") as im: w, h = im.size
    k = min(1, 1600 / max(w, h)); return round(w * k), round(h * k)

def links():
    """{hub}, {tbilisi} ... -> the address Blogger gave each scheduled post (brand/travel-posts.json)"""
    return {p["key"]: re.sub(r"^https?://[^/]+", "", p.get("url") or "") or "#" + p["key"] for p in json.loads((ROOT / "brand" / "travel-posts.json").read_text(encoding="utf-8"))["posts"]}

def parse(folder):
    raw = (folder / "src" / "post.txt").read_text(encoding="utf-8")
    for k, v in links().items(): raw = raw.replace("{" + k + "}", v)
    head, body = raw.split("\n---\n", 1)
    return dict((k.strip(), v.strip()) for k, v in (l.split(":", 1) for l in head.splitlines() if ":" in l)), body

def figure(folder, name):
    import cv2, numpy as np, travel_video as T
    c = json.loads((folder / "src" / f"{name}.json").read_text(encoding="utf-8")); C = T.Canvas("long"); C.card = (0, 0, c.pop("w", 1200), c.pop("h", 720))
    im = T.card(C, c, 99); a = im[:, :, 3]; ys = np.where(a.max(1) > 0)[0]; im = im[ys[0]:ys[-1] + 1]
    al = im[:, :, 3:4] / 255.0; rgb = (im[:, :, :3] * al + 255 * (1 - al)).astype("uint8"); out = folder / "images" / f"{name}.png"; out.parent.mkdir(exist_ok=True)
    cv2.imencode(".png", rgb[:, :, ::-1])[1].tofile(str(out)); return rgb.shape[1], rgb.shape[0]

def build(folder, preview=False):
    folder = pathlib.Path(folder).resolve(); m, body = parse(folder); slug = folder.name; out, faq, imgs = [], [], []
    vids = json.loads((ROOT / "shorts" / "travel-ids.json").read_text(encoding="utf-8")) if (ROOT / "shorts" / "travel-ids.json").exists() else {}
    P = '<p style="margin:0 0 1.1em;">'; lines = body.strip().splitlines(); i = 0; first = True; cover = ""
    def fig(src, alt, cap, w, h, eager=False):
        c = f'<figcaption style="font-size:15px;color:#555;margin-top:6px;">{inline(cap)}</figcaption>' if cap else ""
        mw = "max-width:460px;margin:1.2em auto;" if h > w else "margin:1.2em 0;"
        return f'<figure style="{mw}"><img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="{"eager" if eager else "lazy"}" style="width:100%;height:auto;border-radius:8px;display:block;">{c}</figure>'
    while i < len(lines):
        l = lines[i].strip(); i += 1
        if not l: continue
        if l.startswith("!cover "):
            a = [x.strip() for x in l[7:].split("|")]; n = f"cover-{slug}"; src = photo_src(n, preview); w, h = size(n); cover = src; imgs.append(src); out.append(fig(src, a[1], "", w, h, True))
        elif l.startswith("!photo "):
            a = [x.strip() for x in l[7:].split("|")]; src = photo_src(a[0], preview); w, h = size(a[0]); imgs.append(src); out.append(fig(src, a[1], a[2] if len(a) > 2 else "", w, h))
        elif l.startswith("!fig "):
            a = [x.strip() for x in l[5:].split("|")]; w, h = figure(folder, a[0]); src = (folder / "images" / f"{a[0]}.png").as_uri() if preview else f"{PAGES}/posts/{slug}/images/{a[0]}.png"; out.append(fig(src, a[1], a[2] if len(a) > 2 else "", w, h))
        elif l.startswith("!video "):
            a = [x.strip() for x in l[7:].split("|")]; kind, vid = a[0].split(); v = vids.get(vid, {}).get("video")
            if v:      # the player appears only once the scheduled video is public (its own release time)
                at = vids[vid].get("at", ""); t = html.escape(a[1])
                out.append(f'<div class="vp-vid" data-at="{at}" data-src="https://www.youtube.com/embed/{v}" data-title="{t}" style="display:none;max-width:{"360px" if kind == "short" else "100%"};margin:1.2em auto;"><div style="position:relative;padding-top:{"177.78%" if kind == "short" else "56.25%"};"></div></div>')
                out.append("<script>document.querySelectorAll('.vp-vid').forEach(function(d){if(d.dataset.done||Date.now()<Date.parse(d.dataset.at))return;d.dataset.done=1;var f=document.createElement('iframe');f.src=d.dataset.src;f.title=d.dataset.title;f.loading='lazy';f.allowFullscreen=true;f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:8px';d.firstChild.appendChild(f);d.style.display='block'});</script>")
        elif l.startswith("## "): out.append(f'<h2 style="color:#1B2A41;font-size:1.45em;line-height:1.3;margin:1.5em 0 .5em;">{inline(l[3:])}</h2>')
        elif l.startswith("### "): out.append(f'<h3 style="color:#1B2A41;font-size:1.15em;margin:1.2em 0 .4em;">{inline(l[4:])}</h3>')
        elif l.startswith("> "): out.append(f'<div style="background:#F7FAF8;border-left:5px solid #1E8E5A;border-radius:8px;padding:12px 16px;margin:1.1em 0;">{inline(l[2:])}</div>')
        elif l.startswith("- "):
            it = [l[2:]]
            while i < len(lines) and lines[i].startswith("- "): it.append(lines[i][2:]); i += 1
            out.append('<ul style="margin:0 0 1.1em;padding-left:22px;">' + "".join(f'<li style="margin-bottom:.4em;">{inline(x)}</li>' for x in it) + "</ul>")
        elif l.startswith("|"):
            rows = [l]
            while i < len(lines) and lines[i].startswith("|"): rows.append(lines[i]); i += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]; hd = rows[0]
            th = "".join(f'<th style="text-align:left;padding:10px 12px;background:#1B2A41;color:#fff;font-size:16px;">{inline(c)}</th>' for c in hd)
            tb = "".join("<tr>" + "".join(f'<td data-col="{html.escape(plain(hd[j]))}" style="padding:10px 12px;border-top:1px solid #ddd;vertical-align:top;{"font-weight:700;color:#1B2A41;" if j == 0 else ""}">{inline(c)}</td>' for j, c in enumerate(r)) + "</tr>" for r in rows[1:])
            out.append(f'<div class="vp-gridwrap" style="overflow-x:auto;margin:1em 0 1.3em;"><table class="vp-grid" style="width:100%;min-width:560px;border-collapse:collapse;font-size:17px;border:1px solid #ddd;"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
        elif l.startswith("Q: "):
            q = l[3:]; a = lines[i].strip()[3:]; i += 1; faq.append((q, a)); out.append(f'<h3 style="color:#1B2A41;font-size:1.12em;margin:1.1em 0 .3em;">{inline(q)}</h3>{P}{inline(a)}</p>')
        elif first:
            first = False
            out.append(f'<p style="font-size:1.25em;line-height:1.5;color:#1B2A41;font-weight:600;">{inline(l)}</p>\n<!--more-->\n{STYLE}\n'
                       f'<p style="font-size:15px;color:#555;"><em>Prices and hours checked {m["checked"]} · {author.BYLINE} · From our own winter trip on a group package tour, self-paid with no sponsor; "we" means Prof. H and the tour group. Stop times come from our photo timestamps. Prices are current ones we looked up, not what we paid. An AI workflow helped draft the text from Prof. H&#39;s notes and checked sources. Faces are blurred. This post has no affiliate links; the site shows ads.</em></p>')
        else: out.append(f"{P}{inline(l)}</p>")
    iso = m.get("iso", "2026-12-16")
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": m["title"], "description": m["desc"], "image": [x for x in imgs if not preview][:3], "dateModified": iso, "author": author.PERSON,
           "publisher": {"@type": "Organization", "name": "Verdict Picks", "url": SITE + "/"}, "about": {"@type": "Place", "name": m["place"]}, "inLanguage": "en-US"}
    ld = [art] + ([{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}] if faq else [])
    doc = '<div class="vp-post" style="font-size:19px;line-height:1.6;color:#222;">\n' + "\n".join(out) + "\n" + "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + "\n</div>\n"
    f = folder / ("preview.html" if preview else "post.html")
    if preview: f = ROOT / ".local" / "travel" / "preview" / f"{slug}.html"; f.parent.mkdir(parents=True, exist_ok=True); doc = f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><body style="margin:0 auto;max-width:760px;padding:12px;font-family:Arial"><h1>{html.escape(m["title"])}</h1>{doc}'
    f.write_text(doc, encoding="utf-8"); return f, m

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")] or sorted(str(p.parent.parent) for p in (ROOT / "posts").glob("*/src/post.txt"))
    for x in a: print(build(x, "--preview" in sys.argv)[0])
