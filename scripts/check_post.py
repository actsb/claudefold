#!/usr/bin/env python3
"""Audit a Blogger post: word/char counts, placeholders, tag balance, embeds, links.

Usage: python3 scripts/check_post.py posts/<slug>/post.html
Exit code 1 if a hard check fails.
"""
import re, sys, html, pathlib
from html.parser import HTMLParser

VOID = {"br","img","hr","input","meta","link","source","area","base","col","embed","param","track","wbr"}

# Amazon Associates Program Policies (see daily/README.md §0): Amazon customer reviews, star ratings and prices may be shown
# only through the Creators API / PA-API. FAIL = what the policy names; WARN = wording to look at, not a breach by itself.
AMAZON_FAIL = [
    ("Amazon star figure", r"\bAmazon\b[^.<]{0,60}?\b\d(?:\.\d)?\s*(?:stars?|out of 5)\b"),
    ("Amazon star figure", r"\b\d(?:\.\d)?\s*(?:stars?|out of 5)\b[^.<]{0,40}?\b(?:on|at|from)\s+Amazon\b"),
    ("Amazon rating or review count", r"\b\d[\d,.]*\+?\s*(?:global\s+)?(?:Amazon\s+)?(?:ratings?|reviews?|reviewers)\b[^.<]{0,40}?\b(?:on|at|from)\s+Amazon\b"),
    ("Amazon rating or review count", r"\b\d[\d,.]*\+?\s*(?:global\s+)?Amazon\s+(?:ratings?|reviews?|reviewers|shoppers have rated)\b"),
    ("Amazon rating or review count", r"\bAmazon(?:'s)?\s+(?:ratings?|reviews?)\b[^.<]{0,30}?\b\d[\d,.]{2,}"),
    ("five-star share", r"\b\d{1,3}\s?%\s+(?:of\s+[^.<]{0,30}?)?(?:five|5)[- ]stars?\b|\b(?:five|5)[- ]star\s+on\s+~?\d"),
    ("Amazon customer Q&A", r"\bAmazon(?:'s)?\s+(?:Q&A|questions and answers|customer questions)\b|questions and answers for the\b"),
    ("Amazon-review digest", r"\b(?:TheReviewIndex|ReviewMeta|Fakespot)\b"),
    ("Amazon price", r"\$\d[\d,.]*[^.<$]{0,40}?\b(?:on|at)\s+Amazon\b(?!\s+(?:button|link))"),
    ("Amazon price", r"\bAmazon(?:'s)?\s+(?:price|low|record low|sale price|deal price|list price)\b"),
    ("Amazon price tracker", r"\b(?:camelcamelcamel|Keepa)\b"),
]
AMAZON_WARN = [
    ("mentions Amazon reviews: paraphrase themes only, never quotes, counts or stars", r"\bAmazon(?:'s)?\s+(?:customer\s+)?(?:ratings?|reviews?|reviewers)\b"),
    ("Amazon rank or badge claim: prefer 'our top pick'", r"\bAmazon's\s+(?:#|No\.\s?)1\b|#1\s+(?:on|at)\s+Amazon\b|\bAmazon's\s+Choice\b|\bNo\.\s?1\s+(?:in|spot in)\s+Amazon|\bAmazon's\s+best[- ]selling\b"),
]

FROZEN_UNTIL = "2027-01-16"      # ten posts in an index test keep their old HTML until this date; every other post is checked
FROZEN = {"2026-11-tvs-with-the-fewest-ai-features", "2026-11-video-doorbells-without-a-subscription", "2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost",
          "2026-12-humidifier-distilled-water-monthly-cost", "2026-11-kitchenaid-classic-vs-artisan-vs-artisan-mini", "2026-11-ninja-creami-vs-deluxe-vs-swirl",
          "2026-12-sad-lamp-10000-lux-distance", "2026-12-bissell-little-green-vs-hoover-cleanslate-vs-spotclean-pro", "2026-12-power-bank-recalls-airline-rules-2026",
          "2026-11-rechargeable-hand-warmer-recalls-2026"}
PAGES = "https://actsb.github.io/claudefold/"


def drawn(raw, slug=""):
    """Everything drawn in a page (owner, December 31, 2026: real photos only, never a drawing). Small icons (viewBox up to
    64 wide) and the YouTube Short embed are fine; a cover, pin or guide thumbnail must be in brand/real-covers.json."""
    import json
    root = pathlib.Path(__file__).resolve().parent.parent; out = []
    real = json.loads((root / "brand" / "real-covers.json").read_text(encoding="utf-8")).get("covers", {})
    for m in re.finditer(r"<svg\b[^>]*>.*?</svg>", raw, flags=re.S):
        vb = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+)', m.group(0)); width = float(vb.group(1)) if vb else 999
        if width > 64:
            label = re.search(r'aria-label="([^"]*)"', m.group(0)); label = html.unescape(label.group(1))[:70] if label else f"{width:.0f} wide"
            photo = "<image " in m.group(0) and "product render" not in label and "/photos/" in m.group(0)
            out.append(("photo in an SVG frame with drawn labels" if photo else "drawing or name tile (inline SVG)", label))
    for cls, what in (("vp-strip", "story strip"), ("vp-host\"", "host illustration"), ("vp-toon\"", "comic"), ("vp-figure", "infographic")):
        if f'class="{cls}' in raw: out.append((what, f"class {cls.strip(chr(34))}"))
    for tag in re.findall(r"<(?:img|video)\b[^>]*>", raw):
        src = re.search(r'\b(?:src|poster)="([^"]+)"', tag); src = src.group(1).split("?")[0] if src else ""
        if src.startswith("data:") or not src: continue           # the embedded pin: checked through its repo file
        rel = src.replace(PAGES, "")
        cov = re.match(r"(posts/[^/]+)/images/(?:cover|thumb|pin)(?:-\d+)?\.\w+$", rel)
        if "/toon/" in rel or re.search(r"shorts/[\w-]*thumb", rel): out.append(("comic art", rel))
        elif cov and cov.group(1) not in real and not (root / cov.group(1) / "src" / "post.txt").exists(): out.append(("cover, pin or thumbnail that is not a real photo", rel))
        elif re.search(r"/images/(?:cards|strips)/|/images/(?!cover|thumb|pin|photos/)[\w-]+\.(?:svg|png)$", rel): out.append(("drawn picture", rel))
    for pat in (r"illustrated persona", r"Skip the comic", r"Read the comic", r"[Ii]llustrations (?:and the comic )?are ours", r"comic(?:&rsquo;|')s (?:art|characters)", r"shown as name tiles"):
        for m in re.finditer(pat, raw): out.append(("leftover sentence about drawings", m.group(0)))
    return out


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack=[]; self.errors=[]
    def handle_starttag(self, tag, attrs):
        if tag not in VOID: self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID: return
        if self.stack and self.stack[-1]==tag: self.stack.pop()
        elif tag in self.stack:
            while self.stack and self.stack[-1]!=tag: self.errors.append(f"unclosed <{self.stack.pop()}> before </{tag}>")
            self.stack.pop()
        else: self.errors.append(f"stray </{tag}>")

def main(path):
    raw = pathlib.Path(path).read_text(encoding="utf-8")
    body = re.sub(r"<svg.*?</svg>", " ", raw, flags=re.S)           # graphics text is not article text
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    words = re.findall(r"[A-Za-z0-9$][A-Za-z0-9$'’.,%/-]*", text)
    chars_no_space = len(re.sub(r"\s", "", text))
    p = Balance(); p.feed(raw)
    embeds = re.findall(r'youtube\.com/embed/([A-Za-z0-9_\-]{11})', raw)
    amazon = re.findall(r'https://www\.amazon\.com/[^"\s]+', raw)
    placeholders = re.findall(r"<!--SVG:[^>]+-->", raw)
    fails = []
    print(f"file: {path}")
    print(f"size: {len(raw):,} bytes | words: {len(words):,} | characters (no spaces): {chars_no_space:,} | characters (with spaces): {len(text.strip()):,}")
    print(f"headings: h2={raw.count('<h2')} h3={raw.count('<h3')} | tables: {raw.count('<table')} | inline SVGs: {raw.count('<svg')}")
    print(f"YouTube embeds ({len(embeds)}): {', '.join(dict.fromkeys(embeds))}")
    tagged = sum('tag=verdictpicks-20' in a for a in amazon)
    print(f"Amazon links: {len(amazon)} | with tag=verdictpicks-20: {tagged} | missing or placeholder tag: {len(amazon) - tagged}")
    if tagged != len(amazon): fails.append("Amazon link(s) without the live Associates tag")
    if placeholders: fails.append(f"unreplaced SVG placeholders: {placeholders}")
    if p.stack: fails.append(f"unclosed tags at end: {p.stack}")
    if p.errors: fails.append(f"tag balance errors: {p.errors[:5]}")
    min_words = int(sys.argv[sys.argv.index("--min-words") + 1]) if "--min-words" in sys.argv else 7000
    if len(words) < min_words: fails.append(f"word count {len(words)} < {min_words}")
    if re.search(r"<script(?![^>]*application/ld\+json)", raw, flags=re.I): fails.append("contains a non-JSON-LD <script> (Blogger may strip it)")
    # Amazon Associates Program Policies: no Amazon customer reviews or star ratings (or anything built from them) and no
    # Amazon prices unless they come from the Creators API / PA-API. Owner reviews from other retailers and forums are fine.
    seen = set()
    for label, pat in AMAZON_FAIL:
        for m in re.finditer(pat, text, flags=re.I):
            if m.start() in seen: continue
            seen.add(m.start()); fails.append(f"Amazon policy ({label}): …{text[max(0, m.start()-50):m.end()+30].strip()}…")
    warns = sorted({(label, text[max(0, m.start()-40):m.end()+25].strip()) for label, pat in AMAZON_WARN for m in re.finditer(pat, text, flags=re.I)})
    for label, ctx in warns[:12]:
        print(f"WARN: {label}: …{ctx}…")
    # images: Amazon's product images may never be downloaded, cropped, stored or hosted (IP License 2(h), Participation
    # Requirement 6(a)); until the Creators API is in use none may appear at all. Brand press photos need their credit line.
    if re.search(r"(?:src|href)=\"[^\"]*(?:media-amazon\.com|images-amazon\.com|ssl-images-amazon\.com|amazon\.com/images)", raw, flags=re.I):
        fails.append("an Amazon-hosted product image (only live Creators API image links are allowed, and only in phase 2: daily/image-plan-2026-10-23.md)")
    if re.search(r"/images/photos/", raw) and "Our photo" not in raw and "Image credits:" not in raw:
        fails.append("product photos without a credit (cards.json photo.credit, product_photos.py)")
    if re.search(r"raw\.githubusercontent\.com(/|%2F)", raw, flags=re.I): fails.append("hotlinks raw.githubusercontent.com (serve images from https://actsb.github.io/claudefold/ instead)")
    if re.search(r"/home/user/|home%2Fuser", raw): fails.append("an absolute container path leaked into a URL")
    if re.search(r'class="vp-imgslot"|IMAGE SLOT', raw): fails.append("a visible placeholder box (vp-imgslot / IMAGE SLOT) would show on the live page")
    if re.search(r"\bWRITE\b", re.sub(r"<!--.*?-->", " ", raw, flags=re.S)): fails.append("an unfinished WRITE marker would show on the live page")
    slug = pathlib.Path(path).resolve().parent.name
    pics = drawn(raw, slug)
    if pics and slug in FROZEN and __import__("datetime").date.today().isoformat() <= FROZEN_UNTIL:
        print(f"NOTE: {len(pics)} drawn pictures stay until {FROZEN_UNTIL} (index-test post)")
    else:
        for what, where in pics[:8]: fails.append(f"no drawings in posts ({what}): {where}")
    for f in fails: print("FAIL:", f)
    print("RESULT:", "FAIL" if fails else "PASS")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "posts/2026-09-best-robot-vacuums/post.html")
