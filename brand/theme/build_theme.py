#!/usr/bin/env python3
"""Build the Verdict Picks Blogger theme and the All Guides page.

  python3 brand/theme/build_theme.py            # writes theme.xml and ../pages/all-guides.html
  python3 brand/theme/build_theme.py --preview DIR   # also writes static previews (home, post, page) into DIR

categories.json is the one place that says which labels belong to which category. theme.js sorts new posts by the
same table in the reader's browser, so a new post shows up in its category without rebuilding anything.
"""
import datetime, html, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SITE = "https://acts39.blogspot.com"
PAGES = "https://actsb.github.io/claudefold/"
CATS = json.loads((HERE / "categories.json").read_text("utf-8"))
ICONS = json.loads((HERE / "icons.json").read_text("utf-8"))
ORDER = ["travel", "deals", "car", "kitchen", "cleaning", "pets", "comfort", "tech"]   # same as ORDER in theme.js
esc = lambda s: html.escape(s, quote=True)
BY = {c["id"]: c for c in CATS}

def cat_of(labels):
    for cid in ORDER:
        if set(labels) & set(BY[cid]["labels"]):
            return cid
    return "tech"

def posts(now=None):
    """Every live post, newest first, from site-index.json plus the published travel posts."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    out = []
    for p in json.loads((ROOT / "brand/site-index.json").read_text("utf-8")):
        cover = f"{PAGES}{p['dir']}/images/cover.jpg" if (ROOT / p["dir"] / "images/cover.jpg").exists() else ""
        out.append(dict(url=p["url"], title=p["title"], labels=p["labels"], img=cover, updated=p["updated"], blurb=p.get("blurb", ""),
                        sort=datetime.datetime.strptime(p["updated"], "%B %d, %Y").strftime("%Y-%m-%d")))
    for p in json.loads((ROOT / "brand/travel-posts.json").read_text("utf-8"))["posts"]:
        t = datetime.datetime.fromisoformat(p["publish"])
        if t > now:
            continue
        m = re.search(r'<img src="([^"]+)"', (ROOT / "posts" / p["slug"] / "post.html").read_text("utf-8"))
        img = re.sub(r"/s\d+/", "/w640-h336-c/", m.group(1)) if m else ""
        out.append(dict(url=p["url"], title=p["title"], labels=["Georgia and Türkiye Trip"], img=img,
                        updated=t.strftime("%B %-d, %Y") if sys.platform != "win32" else t.strftime("%B %d, %Y"), blurb="", sort=t.strftime("%Y-%m-%d")))
    # live posts that are in neither list
    out.append(dict(url=SITE + "/2026/12/20-of-youtubes-most-watched-travel.html", title="20 of YouTube's Most-Watched Travel Videos and the Gear for Each", labels=["Travel Gear"],
                    img=PAGES + "posts/2026-12-most-watched-travel-videos-gear/images/cover.jpg", updated="December 24, 2026", blurb="", sort="2026-12-24"))
    out.sort(key=lambda p: p["sort"], reverse=True)
    for p in out:
        p["cat"] = cat_of(p["labels"])
    return out

def icon(cid):
    return f"<svg viewBox='0 0 24 24' aria-hidden='true'>{ICONS[cid]}</svg>"

LOGO = ("<svg viewBox='0 0 40 40' aria-hidden='true'><rect width='40' height='40' rx='10' fill='#1B2A41'/><circle cx='20' cy='20' r='13' fill='#1E8E5A'/>"
        "<path d='M13.500 20.500l4.500 4.500 9-10' fill='none' stroke='#fff' stroke-width='3.600' stroke-linecap='round' stroke-linejoin='round'/></svg>")

SVG = {k: f"<svg aria-hidden='true' class='ic' viewBox='0 0 24 24'>{d}</svg>" for k, d in {
    "bell": "<path d='M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4'/>",
    "find": "<circle cx='11' cy='11' r='7'/><path d='M16.500 16.500L21 21'/>",
    "save": "<path d='M6 4h12v17l-6-4.500L6 21z'/>",
    "star": "<path d='M12 3l2.800 5.700 6.200.9-4.500 4.400 1.100 6.200L12 17.300 6.400 20.200 7.500 14 3 9.600l6.200-.9z'/>",
    "play": "<rect height='14' rx='4' width='20' x='2' y='5'/><path d='M10 9l5 3-5 3z'/>",
    "pin": "<path d='M9 3h6l-1 7 4 4H6l4-4zM12 14v7'/>",
    "user": "<circle cx='10' cy='8' r='4'/><path d='M3 20c0-4 3-6 7-6s5 1 6 2M19 8v6M16 11h6'/>",
    "cal": "<rect height='16' rx='2' width='18' x='3' y='5'/><path d='M3 10h18M8 3v4M16 3v4'/>",
    "rss": "<path d='M5 11a8 8 0 0 1 8 8M5 5a14 14 0 0 1 14 14'/><circle cx='6' cy='18' r='1.500'/>",
}.items()}

def nav():
    li = "".join(f"<li><a data-c='{c['id']}' href='/p/all-guides.html#{c['id']}'>{esc(c['name'])}</a></li>" for c in CATS)
    return (li + "<li class='tool'><a data-c='recall' href='/p/recall-check.html'>Recall Check</a></li>"
            "<li class='tool'><a data-c='price' href='/p/price-check.html'>Price Check</a></li>")

def search(ident, ph, q=False):
    qa = " expr:data-q='data:view.search.query'" if q else ""
    return (f"<form action='/search' class='srch' method='get' role='search'><input aria-label='Search guides' id='{ident}' name='q'{qa} placeholder='{ph}' required='required' type='search'/>"
            "<button type='submit'>Search</button></form>")

def header(q=True):
    return (f"<a class='skip' href='#main'>Skip to content</a><header class='hd'><div class='wrap'><div class='hd-top'><a class='brand' href='/'>{LOGO}<span>Verdict Picks</span></a>"
            f"{search('q1', 'Search guides', q)}<a aria-label='Search' class='hd-find' href='/#q2'>{SVG['find']}</a><a class='hd-saved' href='/#saved'>{SVG['save']}<span class='t'>Saved</span><span class='n'></span></a>"
            f"<a class='fl-btn' data-follow='1' href='/p/follow-verdict-picks.html'>{SVG['bell']}Follow</a></div><nav aria-label='Categories'><ul class='cats'>{nav()}</ul></nav></div></header>")

HERO_TEXT = ("<div><h1>Know which one to buy before you pay.</h1><p>We compare published lab tests, recalls, store prices and three-year costs, then name the model to buy and the one to skip.</p>"
             + search("q2", "Try &quot;robot vacuum&quot; or a model number") +
             "<ul class='quick'><li><a href='/p/robot-vacuums.html'>Robot vacuums</a></li><li><a href='/p/wireless-earbuds.html'>Earbuds</a></li><li><a href='/p/power-stations.html'>Power stations</a></li><li><a href='/p/best-sellers.html'>Best sellers</a></li></ul></div>")

SHORTS = [("ep1", "/2026/11/robot-vacuums-without-camera-2026.html", "Is your robot vacuum filming you?"),
          ("ep5", "/2026/11/kindle-vs-paperwhite-vs-colorsoft-vs.html", "Which Kindle survives the bath?"),
          ("ep10", "/2026/11/kitchenaid-classic-vs-artisan-vs-mini.html", "Why does the small mixer cost more?"),
          ("ep14", "/2026/09/apple-airtag-2-review-2026.html", "Which phones can use an AirTag?")]

def home_after():
    tiles = "".join(f"<a class='tile' href='/p/all-guides.html#{c['id']}'>{icon(c['id'])}<span><b>{esc(c['name'])}</b><span>{esc(c['blurb'])}</span></span></a>" for c in CATS)
    rows = "".join(f"<section class='rowsec' data-c='{c['id']}'><div class='sec-h'><h2>{esc(c['name'])}</h2><a href='/p/all-guides.html#{c['id']}'>See all</a></div></section>" for c in CATS)
    sh = "".join(f"<article class='card'><img alt='' height='1920' loading='lazy' src='{PAGES}shorts/{e}-thumb.jpg' width='1080'/><h3><a href='{u}'>{esc(t)}</a></h3><span class='meta'>Short video and full guide</span></article>" for e, u, t in SHORTS)
    return {"tiles": f"<section class='wrap sec'><div class='sec-h'><h2>Browse by category</h2><a href='/p/all-guides.html'>All guides</a></div><div class='tiles'>{tiles}</div></section>",
            "saved": "<section class='wrap sec' hidden='hidden' id='saved'><div class='sec-h'><h2>Your saved guides</h2></div><p class='empty'>Nothing saved yet. Press Save on any guide and it will be here on your next visit, on this device only.</p><div class='grid four'></div></section>",
            "rest": ("<section class='wrap sec'><div class='tools'><div class='toolbox warn'><h2>Is yours recalled?</h2><p>Look up a brand or model in US safety recalls. Updated every Saturday.</p><a class='btn' href='/p/recall-check.html'>Check for a recall</a></div>"
                     "<div class='toolbox'><h2>Is that a good price?</h2><p>The price that makes each of our picks worth buying, with dated prices from US stores.</p><a class='btn' href='/p/price-check.html'>Check a price</a></div></div></section>"
                     f"<section class='wrap sec'><div class='rows' data-home='1'>{rows}</div></section>"
                     f"<section class='wrap sec'><div class='sec-h'><h2>One-minute versions</h2><a href='/p/verdict-picks-toon.html'>All episodes</a></div><div class='grid four shorts'>{sh}</div></section>")}

# One list feeds the Follow panel, the footer band and (through theme.js) the box in every post and the follow page.
CAL = ("https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Verdict+Picks%3A+new+recalls+and+price+calls&amp;dates=20270102T150000Z/20270102T151500Z"
       "&amp;recur=RRULE:FREQ%3DWEEKLY%3BBYDAY%3DSA&amp;trp=false&amp;details=https%3A%2F%2Facts39.blogspot.com%2Fp%2Frecall-check.html")
# Google favorites is left out on purpose: on 2026-12-31 its tool answered "no results" for acts39.blogspot.com.
WAYS = [("blogger", "user", "https://www.blogger.com/follow.g?blogID=9072207571822466986", "Follow with your Google account", "New guides in your Blogger reading list"),
        ("youtube", "play", "https://www.youtube.com/@profhlab?sub_confirmation=1", "Subscribe on YouTube", "One-minute versions of the guides"),
        ("pinterest", "pin", "https://www.pinterest.com/profhlab/", "Follow on Pinterest", "New guides as pins"),
        ("calendar", "cal", CAL, "Saturday reminder", "A weekly Google Calendar note for new recalls"),
        ("feedly", "rss", "https://feedly.com/i/subscription/feed%2Fhttps%3A%2F%2Facts39.blogspot.com%2Ffeeds%2Fposts%2Fdefault", "Follow in Feedly", "Any other RSS reader: paste our address")]
WAY_LIST = "<ul class='ways'>" + "".join(f"<li class='w-{k}'><a data-way='{k}' href='{u}' rel='noopener' target='_blank'>{SVG[i]}<span><b>{t}</b><span>{d}</span></span></a></li>" for k, i, u, t, d in WAYS) + "</ul>"
FOLLOW = ("<section class='follow'><div class='wrap'><div><h2>Get the next guide</h2><p>New and updated guides every week. Recalls every Saturday.</p></div>"
          f"<a class='btn fl-open' data-follow='1' href='/p/follow-verdict-picks.html'>{SVG['bell']}Follow Verdict Picks</a></div></section>"
          "<dialog aria-labelledby='fl-h' class='fl-dlg' id='fl'><button aria-label='Close' class='fl-x' type='button'>&#215;</button><h2 id='fl-h'>Follow Verdict Picks</h2>"
          f"<p>Free. Pick the place you already look.</p>{WAY_LIST}</dialog>")
FOOT = ("<footer class='ft'><div class='wrap'><nav aria-label='About this site'><a href='/p/all-guides.html'>All guides</a><a href='/p/about-verdict-picks.html'>About</a><a href='/p/how-we-rank-products.html'>How we rank</a>"
        "<a href='/p/affiliate-disclosure.html'>Affiliate disclosure</a><a href='/p/privacy-cookie-policy.html'>Privacy</a><a href='/p/contact-us.html'>Contact</a></nav>"
        "<p>As an Amazon Associate I earn from qualifying purchases.</p><p>Guides compare published tests, prices and owner reports. We did not test the products ourselves.</p></div></footer>")
SIDE = ("<aside class='side'><div><div class='rel' hidden='hidden'><h2 class='relname'>More guides</h2></div><a class='go w' href='/p/recall-check.html'>Is yours recalled? Check the model</a>"
        "<a class='go' href='/p/price-check.html'>Is today&#8217;s price good? Check it</a></div></aside>")
MORE = "<section class='more' hidden='hidden'><div class='sec-h'><h2 class='relname'>More guides</h2><a href='/p/all-guides.html'>All guides</a></div><div class='grid four'></div></section>"

def static_card(p):
    img = f'<img src="{esc(p["img"])}" alt="" width="1200" height="630" loading="lazy">' if p["img"] else '<span class="ph"></span>'
    return f'<article class="card">{img}<h3><a href="{p["url"]}">{esc(p["title"])}</a></h3><span class="meta">Updated {p["updated"]}</span></article>'

def all_guides(ps):
    jump = "".join(f'<li><a href="#{c["id"]}">{esc(c["name"])}</a></li>' for c in CATS)
    out = [f'<!-- Generated by brand/theme/build_theme.py. Do not edit by hand. -->\n<div id="guides" data-static="1">\n<p>Every Verdict Picks guide in one place, sorted by category, with the most recently updated first.</p>\n<ul class="quick">{jump}</ul>']
    for c in CATS:
        l = [p for p in ps if p["cat"] == c["id"]]
        out.append(f'<section class="sec" id="{c["id"]}"><div class="sec-h"><h2>{esc(c["name"])}</h2></div><p>{esc(c["blurb"])}</p>\n<div class="grid">' + "\n".join(static_card(p) for p in l) + "</div></section>")
    return "\n".join(out) + "\n</div>\n"

def css(): return (HERE / "theme.css").read_text("utf-8")
def baked(ps):
    rows = [[p["url"].replace(SITE, ""), p["title"], p["img"].replace(PAGES + "posts/", "~"), p["cat"], p["sort"], [l for l in p["labels"] if l not in ("Amazon Finds", "Best Sellers")], int((ROOT / p["img"].replace(PAGES, "").replace("cover.jpg", "thumb.jpg")).is_file() and "cover.jpg" in p["img"])] for p in ps]
    return json.dumps(rows, ensure_ascii=True, separators=(",", ":"))

def js(ps=None): return (HERE / "theme.js").read_text("utf-8").replace("__POSTS__", baked(ps or posts())).replace("__PAGES__", PAGES).replace("__CATS__", json.dumps([{k: c[k] for k in ("id", "name", "labels")} for c in CATS], ensure_ascii=True))
FONT = "<link href='https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&amp;display=swap' rel='stylesheet'/>"

def theme():
    h = home_after()
    t = (HERE / "theme.tpl.xml").read_text("utf-8")
    for k, v in {"CSS": css(), "JS": js(), "FONT": FONT, "HEADER": header(), "HERO_TEXT": HERO_TEXT, "TILES": h["tiles"], "SAVED": h["saved"], "REST": h["rest"],
                 "FOLLOW": FOLLOW, "FOOT": FOOT, "SIDE": SIDE, "MORE": MORE}.items():
        t = t.replace("{{" + k + "}}", v)
    assert "{{" not in t, "unfilled slot"
    import xml.dom.minidom; xml.dom.minidom.parseString(t.encode("utf-8"))
    return t

def lb(p):
    return "<span class='lb' hidden='hidden'>" + "".join(f"<i>{esc(l)}</i>" for l in p["labels"]) + "</span>"

def srv_card(p, new=False):
    return (f"<article class='card' data-pub='{p['sort']}T12:00:00Z'><img alt='' height='630' loading='lazy' src='{p['img']}' width='1200'/>"
            f"{lb(p)}<h3><a href='{p['url']}'>{esc(p['title'])}</a></h3><span class='meta'><b></b> · {p['updated']}</span></article>")

def preview(out, ps):
    out.mkdir(parents=True, exist_ok=True); h = home_after()
    def doc(view, main):
        head = header(False)
        return (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Verdict Picks</title>{FONT}<style>{css()}</style></head>"
                f"<body data-view='{view}'>{head}<main id='main'>{main}</main>{FOLLOW}{FOOT}<script>{js()}</script></body></html>")
    f = next(p for p in ps if "earbuds" in p["url"])
    lead = f"<a class='lead' href='{f['url']}'><img alt='' height='630' src='{f['img']}' width='1200'/><div><span class='meta'><b>Featured guide</b></span><b>{esc(f['title'])}</b></div></a>"
    latest = "<section class='wrap sec'><div class='sec-h'><h2>New and updated guides</h2><a href='/p/all-guides.html'>All guides</a></div><div class='grid' data-latest='1'>" + "".join(srv_card(p) for p in ps[:6]) + "</div></section>"
    (out / "home.html").write_text(doc("home", f"<section class='hero'><div class='wrap'>{HERO_TEXT}{lead}</div></section>{h['saved']}{h['tiles']}{latest}{h['rest']}"), "utf-8")
    p = next(p for p in ps if "dog-food" in p["url"])
    body = (ROOT / "posts/2026-12-dog-food-price-per-pound-chewy-walmart-target-costco/post.html").read_text("utf-8")
    (out / "post.html").write_text(doc("post", f"<div class='wrap art'>{lb(p)}<article><p class='crumb'><a href='/'>Home</a> / <a class='c' href='/p/all-guides.html'>Guides</a></p><h1>{esc(p['title'])}</h1><div class='byl'><span class='meta'>Published December 11, 2026</span></div><div class='post-body'>{body}</div>{MORE}</article>{SIDE}</div>"), "utf-8")
    (out / "guides.html").write_text(doc("page", f"<div class='wrap art wide'><article><h1>All Guides</h1><div class='post-body'>{all_guides(ps)}</div></article></div>"), "utf-8")
    feed = {"feed": {"entry": [{"link": [{"rel": "alternate", "href": p["url"]}], "title": {"$t": p["title"]}, "category": [{"term": l} for l in p["labels"]],
            "media$thumbnail": {"url": p["img"]}, "published": {"$t": p["sort"] + "T12:00:00Z"}} for p in ps]}}
    (out / "feed.json").write_text(json.dumps(feed), "utf-8")

if __name__ == "__main__":
    ps = posts()
    (HERE.parent / "pages/all-guides.html").write_text(all_guides(ps), "utf-8")
    from collections import Counter; print(Counter(p["cat"] for p in ps), len(ps))
    for c in CATS: print(c["id"], [p["url"].split("/")[-1][:28] for p in ps if p["cat"] == c["id"]])
    if "--preview" in sys.argv: preview(pathlib.Path(sys.argv[sys.argv.index("--preview") + 1]), ps)
    if (HERE / "theme.tpl.xml").exists(): (HERE / "theme.xml").write_text(theme(), "utf-8"); print("theme.xml", (HERE / "theme.xml").stat().st_size)
