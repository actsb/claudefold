#!/usr/bin/env python3
"""List every picture on the live blog: real photo, drawn, or name tile (owner, December 31, 2026: no drawings anywhere).
  python3 scripts/image_audit.py --label before --out research/image-audit-2026-12-31.json [--save <folder>]
Reads the public feeds (posts and pages, full HTML), so it needs no key. --save keeps a copy of each page's HTML first.
A picture the theme hides still counts. Each run is stored under its label, so before and after stay side by side."""
import urllib.error, datetime, html, json, pathlib, re, sys, urllib.request


def opened(req, timeout=60):
    """urlopen with three tries: Blogger drops a connection now and then."""
    import time
    for k in range(4):
        try: return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError: raise
        except OSError:
            if k == 3: raise
            time.sleep(2 * (k + 1))


ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_post

SITE, PAGES = "https://acts39.blogspot.com", "https://actsb.github.io/claudefold/"


def feed(kind):
    """Every live post or page with its full HTML. Blogger returns fewer entries than asked when they are long, so go in
    small steps by position, several requests at a time."""
    from concurrent.futures import ThreadPoolExecutor

    def get(start, n):
        u = f"{SITE}/feeds/{kind}/default?alt=json&max-results={n}&start-index={start}"
        with opened(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 image-audit"}), timeout=60) as r:
            return json.load(r)["feed"]
    total = int(get(1, 1)["openSearch$totalResults"]["$t"])
    with ThreadPoolExecutor(6) as ex:
        entries = [e for part in ex.map(lambda s: get(s, 1).get("entry", []), range(1, total + 1)) for e in part]
    out = {}
    for x in entries:
        url = next((l["href"] for l in x["link"] if l["rel"] == "alternate"), "")
        out[url] = {"url": url, "title": x["title"]["$t"], "html": x.get("content", x.get("summary", {})).get("$t", "")}
    if len(out) != total: print(f"WARN: {kind}: {total} in the feed, {len(out)} read")
    return list(out.values())


def where(tag_pos, raw):
    before = raw[max(0, tag_pos - 900): tag_pos]
    for c, n in (("vp-pin", "pin"), ("vp-guides", "guide card"), ("vp-card", "product card"), ("vp-lc-img", "link card"), ("vp-toon", "comic"), ("vp-top", "product card")):
        if c in before: return n
    return "body"


def pictures(raw, real):
    out = []
    for m in re.finditer(r"<svg\b[^>]*>.*?</svg>", raw, flags=re.S):
        vb = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+)', m.group(0)); w = float(vb.group(1)) if vb else 999
        if w <= 64: continue
        lab = re.search(r'aria-label="([^"]*)"', m.group(0)); lab = html.unescape(lab.group(1)) if lab else ""
        s = m.group(0); kind = "photo" if re.search(r"<image [^>]*(/photos/|data:image/jpeg)", s) else "tile" if 'x="60" y="60" width="480" height="280"' in s else "drawn"
        out.append({"kind": kind, "place": where(m.start(), raw), "what": lab[:100] or "inline SVG"})
    for m in re.finditer(r"<(?:img|video)\b[^>]*>", raw):
        s = re.search(r'\b(?:src|poster)="([^"]+)"', m.group(0)); s = s.group(1) if s else ""
        rel = s.split("?")[0].replace(PAGES, "")
        cov = re.match(r"(posts/[^/]+)/images/(cover|thumb|pin)(?:-\d+)?\.\w+$", rel)
        if s.startswith("data:"):                       # the pin, embedded when the post was last published
            at = re.search(r'alt="([^"]*)"', m.group(0)); out.append({"kind": "pin-embedded", "place": "pin", "what": (at.group(1) if at else "")[:80], "bytes": len(s)}); continue
        kind = "photo"
        if cov: kind = "photo" if cov.group(1) in real or cov.group(1) in TRAVEL else "drawn"
        elif "/toon/" in rel or re.search(r"shorts/[\w-]*thumb", rel): kind = "drawn"
        elif re.search(r"/images/(?:cards|strips)/|/images/(?!photos/|noeul/)[\w-]+\.(?:svg|png)$", rel): kind = "drawn"
        out.append({"kind": kind, "place": where(m.start(), raw), "what": rel[-110:]})
    return out


TRAVEL = {p.parent.parent.relative_to(ROOT).as_posix() for p in (ROOT / "posts").glob("*/src/post.txt")}


def main():
    a = sys.argv[1:]; opt = lambda k: a[a.index(k) + 1] if k in a else None
    f = ROOT / (opt("--out") or "research/image-audit.json"); label = opt("--label") or "now"
    real = set(json.loads((ROOT / "brand" / "real-covers.json").read_text(encoding="utf-8"))["covers"]); rows = []
    import site_index
    by_url = {P.get("url"): (k, pathlib.Path(P["dir"]).name) for k, P in site_index.publisher_posts().items()}
    for kind in ("posts", "pages"):
        for e in feed(kind):
            if opt("--save"):
                s = pathlib.Path(opt("--save")) / kind; s.mkdir(parents=True, exist_ok=True)
                (s / (re.sub(r"\W+", "-", e["url"].replace(SITE, "")).strip("-") + ".html")).write_text(e["html"], encoding="utf-8", newline="\n")
            key, d = by_url.get(e["url"], ("", ""))
            pics = pictures(e["html"], real); n = lambda k: sum(p["kind"] == k for p in pics)
            left = [x[1] for x in check_post.drawn(e["html"]) if x[0].startswith("leftover")]
            rows.append({"type": kind[:-1], "url": e["url"], "title": e["title"], "key": key, "dir": d, "frozen_until": check_post.FROZEN_UNTIL if d in check_post.FROZEN else None,
                         "photo": n("photo"), "drawn": n("drawn"), "tile": n("tile"), "pin_embedded": n("pin-embedded"), "leftover_text": left, "pictures": pics})
    t = lambda k, R=rows: sum(r[k] for r in R)
    fr = [r for r in rows if r["frozen_until"]]
    sm = {"checked": datetime.datetime.now().isoformat(timespec="minutes"), "posts": sum(r["type"] == "post" for r in rows), "pages": sum(r["type"] == "page" for r in rows),
          "photo": t("photo"), "drawn": t("drawn"), "tile": t("tile"), "drawn_or_tile_in_frozen_posts": t("drawn", fr) + t("tile", fr),
          "pages_or_posts_with_drawings_outside_frozen": sum(1 for r in rows if not r["frozen_until"] and r["drawn"] + r["tile"])}
    old = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    old[label] = {"summary": sm, "items": rows}
    f.write_text(json.dumps(old, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(sm, indent=1))
    for r in rows:
        if r["drawn"] + r["tile"] + len(r["leftover_text"]): print(f"{r['drawn']:3} drawn {r['tile']:3} tile {r['photo']:3} photo  {r['key'] or r['title'][:50]}{'  (frozen)' if r['frozen_until'] else ''}")


if __name__ == "__main__":
    main()
