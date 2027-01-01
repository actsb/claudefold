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
PHOTOS = json.loads((HERE / "photos.json").read_text("utf-8"))
TRAVEL = json.loads((ROOT / "brand/travel-photos.json").read_text("utf-8"))
def photo(name, size="w1000"):
    """A real photo's address: a file in brand/photos, or one of our own travel photos on Blogger."""
    return re.sub(r"/s\d+/", f"/{size}/", TRAVEL[name]["url"]) if name in TRAVEL else f"{PAGES}brand/photos/{name}"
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
        out.append(dict(url=p["url"], title=p["title"], labels=p["labels"], dir=p["dir"].split("/")[-1], updated=p["updated"], blurb=p.get("blurb", ""),
                        sort=datetime.datetime.strptime(p["updated"], "%B %d, %Y").strftime("%Y-%m-%d")))
    for p in json.loads((ROOT / "brand/travel-posts.json").read_text("utf-8"))["posts"]:
        t = datetime.datetime.fromisoformat(p["publish"])
        out.append(dict(url=p["url"], title=p["title"], labels=["Georgia and Türkiye Trip"], dir=p["slug"], at=int(t.timestamp() * 1000) if t > now else 0,
                        updated=t.strftime("%B %-d, %Y") if sys.platform != "win32" else t.strftime("%B %d, %Y"), blurb="", sort=t.strftime("%Y-%m-%d")))
    # live posts that are in neither list
    out.append(dict(url=SITE + "/2026/12/20-of-youtubes-most-watched-travel.html", title="20 of YouTube's Most-Watched Travel Videos and the Gear for Each", labels=["Travel Gear"],
                    dir="2026-12-most-watched-travel-videos-gear", updated="December 24, 2026", blurb="", sort="2026-12-24"))
    out.sort(key=lambda p: p["sort"], reverse=True)
    for p in out:
        p["cat"] = cat_of(p["labels"])
        name, fit = PHOTOS["posts"].get(p["dir"], ("", ""))
        p["img"], p["fit"] = photo(name, "w800") if name else "", fit
    return out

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
    li = "".join(f"<li><a class='c-{c['id']}' data-c='{c['id']}' href='/p/all-guides.html#{c['id']}'>{esc(c['short'])}</a></li>" for c in CATS)
    return (li + "<li><a data-c='recall' href='/p/recall-check.html'>Recalls</a></li><li><a data-c='price' href='/p/price-check.html'>Prices</a></li>")

def search(ident, ph, q=False):
    qa = " expr:data-q='data:view.search.query'" if q else ""
    return (f"<form action='/search' class='srch' method='get' role='search'><input aria-label='Search guides' id='{ident}' name='q'{qa} placeholder='{ph}' required='required' type='search'/>"
            "<button type='submit'>Search</button></form>")

def header(q=True):
    return ("<a class='skip' href='#main'>Skip to content</a><header class='hd'><div class='wrap'><a class='brand' href='/'><i>Verdict</i> Picks</a>"
            f"<nav aria-label='Categories'><ul class='cats'>{nav()}</ul></nav><div class='hd-t'><a aria-label='Search' class='hd-find' href='/#q2'>{SVG['find']}</a>"
            f"<a class='hd-saved' href='/#saved'>{SVG['save']}<span class='t'>Saved guides</span><span class='n'></span></a>"
            f"<a class='fl-btn' data-follow='1' href='/p/follow-verdict-picks.html'>Follow</a></div></div><div class='hd-s' hidden='hidden'>{search('q1', 'Product, brand or model number', q)}</div></header>")

HERO_TEXT = ("<div class='wrap open'><h1>Buy this one. Skip that one.</h1><div><p>We compare published lab tests, recalls, store prices and three-year costs, then name the model to buy.</p>"
             + search("q2", "Product, brand or model number") + "</div></div>")

def panel(c):
    ph = PHOTOS["panels"].get(c["id"])
    im = (f"<span class='im'><img alt='' height='750' src='{photo(ph[0])}' width='1000'/></span>" if ph else f"<span class='im'><span>{esc(c['blurb'].split(', ')[0])}</span></span>")
    cr = f"<small>{esc(ph[1])}</small>" if ph else ""
    return f"<a class='pn c-{c['id']}{'' if ph else ' no'}' href='/p/all-guides.html#{c['id']}'>{im}<span class='tx'><b>{esc(c['name'])}</b>{esc(c['blurb'])}{cr}</span></a>"

def home_after():
    row = lambda c: f"<section class='rowsec c-{c['id']}' data-c='{c['id']}'><div class='sec-h'><h2>{esc(c['name'])}</h2><a href='/p/all-guides.html#{c['id']}'>See all</a></div></section>"
    rows = "".join(row(c) for c in CATS if c["id"] not in ("travel", "deals"))
    return {"tiles": f"<nav aria-label='Browse by category' class='pns'>{''.join(panel(c) for c in CATS)}</nav>",
            "saved": "<section class='wrap sec' hidden='hidden' id='saved'><div class='sec-h'><h2>Your saved guides</h2></div><p class='empty'>Nothing saved yet. Press Save on any guide and it will be here on your next visit, on this device only.</p><div class='grid four'></div></section>",
            "rest": ("<section class='tools'><div class='toolbox warn'><h2>Is yours recalled?</h2><p>Look up a brand or model in US safety recalls. Updated every Saturday.</p><a class='btn' href='/p/recall-check.html'>Check for a recall</a></div>"
                     "<div class='toolbox'><h2>Is that a good price?</h2><p>The price that makes each of our picks worth buying, with dated prices from US stores.</p><a class='btn' href='/p/price-check.html'>Check a price</a></div></section>"
                     f"<section class='wrap sec'><div class='rows' data-home='1'>{rows}</div></section>"
                     "<section class='band c-deals' data-band='deals' hidden='hidden'><div class='wrap'><div class='sec-h'><h2>Deals and gifts</h2><a href='/p/all-guides.html#deals'>See all</a></div><div class='grid'></div></div></section>"
                     "<section class='wrap sec' data-band='travel' hidden='hidden'><div class='sec-h'><h2>Winter trips, timed</h2><a href='/p/all-guides.html#travel'>See all</a></div><p>Georgia and Türkiye, with our own photos and clock times.</p><div class='rail'></div></section>")}

# One list feeds the Follow panel, the footer band and (through theme.js) the box in every post and the follow page.
CAL = ("https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Verdict+Picks%3A+new+recalls+and+price+calls&amp;dates=20270102T150000Z/20270102T151500Z"
       "&amp;recur=RRULE:FREQ%3DWEEKLY%3BBYDAY%3DSA&amp;trp=false&amp;details=https%3A%2F%2Facts39.blogspot.com%2Fp%2Frecall-check.html")
# Google favorites is left out on purpose: on 2026-12-31 its tool answered "no results" for acts39.blogspot.com.
WAYS = [("blogger", "user", "https://www.blogger.com/follow.g?blogID=9072207571822466986", "Follow with your Google account", "New guides in your Blogger reading list"),
        ("youtube", "play", "https://www.youtube.com/@profhlab?sub_confirmation=1", "Subscribe on YouTube", "One-minute versions of the guides"),
        ("pinterest", "pin", "https://www.pinterest.com/profhlab/", "Follow on Pinterest", "New guides as pins"),
        ("calendar", "cal", CAL, "Saturday reminder", "A weekly Google Calendar note for new recalls"),
        ("rss", "rss", "/feeds/posts/default", "Copy the RSS address", "Paste it into Feedly, Inoreader or any reader")]
WAY_LIST = "<ul class='ways'>" + "".join(f"<li class='w-{k}'><a data-way='{k}' href='{u}' rel='noopener' target='_blank'>{SVG[i]}<span><b>{t}</b><span>{d}</span></span></a></li>" for k, i, u, t, d in WAYS) + "</ul>"
FOLLOW = ("<section class='follow'><div class='wrap'><div><h2>Get the next guide</h2><p>New and updated guides every week. Recalls every Saturday.</p></div>"
          f"<a class='btn y' data-follow='1' href='/p/follow-verdict-picks.html'>Follow Verdict Picks</a></div></section>"
          "<dialog aria-labelledby='fl-h' class='fl-dlg' id='fl'><button aria-label='Close' class='fl-x' type='button'>&#215;</button><h2 id='fl-h'>Follow Verdict Picks</h2>"
          f"<p>Free. Pick the place you already look.</p>{WAY_LIST}</dialog>")
FOOT = ("<footer class='ft'><div class='wrap'><p class='ft-n'>Verdict Picks</p><nav aria-label='About this site'><a href='/p/all-guides.html'>All guides</a><a href='/p/about-verdict-picks.html'>About</a><a href='/p/how-we-rank-products.html'>How we rank</a>"
        "<a href='/p/affiliate-disclosure.html'>Affiliate disclosure</a><a href='/p/privacy-cookie-policy.html'>Privacy</a><a href='/p/contact-us.html'>Contact</a></nav>"
        "<p>As an Amazon Associate I earn from qualifying purchases.</p><p>Guides compare published tests, prices and owner reports. We did not test the products ourselves.</p></div></footer>")
SIDE = ("<aside class='side'><div><div class='rel' hidden='hidden'><h2 class='relname'>More guides</h2></div><a class='go w' href='/p/recall-check.html'>Is yours recalled? Check the model</a>"
        "<a class='go' href='/p/price-check.html'>Is today&#8217;s price good? Check it</a></div></aside>")
MORE = "<section class='more' hidden='hidden'><div class='sec-h'><h2 class='relname'>More guides</h2><a href='/p/all-guides.html'>All guides</a></div><div class='grid four'></div></section>"

def static_card(p):
    return f'<article class="card"><h3><a href="{p["url"]}">{esc(p["title"])}</a></h3><span class="meta">Updated {p["updated"]}</span></article>'

def all_guides(ps):
    jump = "".join(f'<li><a href="#{c["id"]}">{esc(c["name"])}</a></li>' for c in CATS)
    out = [f'<!-- Generated by brand/theme/build_theme.py. Do not edit by hand. -->\n<div id="guides" data-static="1">\n<p>Every Verdict Picks guide in one place, sorted by category, with the most recently updated first.</p>\n<ul class="quick">{jump}</ul>']
    for c in CATS:
        l = [p for p in ps if p["cat"] == c["id"] and not p.get("at")]
        out.append(f'<section class="sec" id="{c["id"]}"><div class="sec-h"><h2>{esc(c["name"])}</h2></div><p>{esc(c["blurb"])}</p>\n<div class="grid">' + "\n".join(static_card(p) for p in l) + "</div></section>")
    return "\n".join(out) + "\n</div>\n"

def css(): return (HERE / "theme.css").read_text("utf-8")
def credits():
    """file name -> credit line, from the licence records"""
    out = {}
    for f in sorted((ROOT / "research/photo-manifests").glob("*.json")):
        d = json.loads(f.read_text("utf-8"))
        for e in d if isinstance(d, list) else [x for v in d.values() if isinstance(v, list) for x in v]:
            if isinstance(e, dict) and e.get("file") and e.get("credit") and e.get("status", "ok") == "ok": out[e["file"].split("/")[-1]] = e["credit"]
    return out

def baked(ps):
    """[path, title, photo, category, date, labels, folder, how to show the photo, time it goes live, photo credit]"""
    cr = credits()
    rows = [[p["url"].replace(SITE, ""), p["title"], p["img"].replace(PAGES + "brand/photos/", "~"), p["cat"], p["sort"], [l for l in p["labels"] if l not in ("Amazon Finds", "Best Sellers")], p["dir"], p["fit"], p.get("at", 0), cr.get(p["img"].split("/")[-1], "")] for p in ps]
    return json.dumps(rows, ensure_ascii=True, separators=(",", ":"))

def js(ps=None): return (HERE / "theme.js").read_text("utf-8").replace("__POSTS__", baked(ps or posts())).replace("__PAGES__", PAGES).replace("__COVERS__", json.dumps(json.loads((ROOT / "brand/real-covers.json").read_text("utf-8"))["covers"], ensure_ascii=True, separators=(",", ":"))).replace("__CATS__", json.dumps([{k: c[k] for k in ("id", "name", "labels")} for c in CATS], ensure_ascii=True))
FONT = "<link href='https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&amp;display=swap' rel='stylesheet'/>"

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
    return (f"<article class='card' data-pub='{p['sort']}T12:00:00Z'>{lb(p)}<h3><a href='{p['url']}'>{esc(p['title'])}</a></h3><span class='meta'><b></b> · {p['updated']}</span></article>")

def preview(out, ps):
    out.mkdir(parents=True, exist_ok=True); h = home_after()
    def doc(view, main):
        head = header(False)
        return (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Verdict Picks</title>{FONT}<style>{css()}</style></head>"
                f"<body data-view='{view}'>{head}<main id='main'>{main}</main>{FOLLOW}{FOOT}<script>{js()}</script></body></html>")
    f = next(p for p in ps if "earbuds" in p["url"])
    lead = f"<a class='lead' href='{f['url']}'>{esc(f['title'])}</a>"
    ps = [p for p in ps if not p.get("at")]
    latest = "<section class='wrap sec'><div class='sec-h'><h2>New and updated guides</h2><a href='/p/all-guides.html'>All guides</a></div><div class='grid' data-latest='1'>" + "".join(srv_card(p) for p in ps[:6]) + "</div></section>"
    (out / "home.html").write_text(doc("home", f"{HERO_TEXT}{h['tiles']}<section class='fe'><div class='wrap'><div class='fe-t'><h2 class='big'>Start with this one</h2>{lead}</div></div></section>{h['saved']}{latest}{h['rest']}"), "utf-8")
    p = next(p for p in ps if "dog-food" in p["url"])
    body = (ROOT / "posts/2026-12-dog-food-price-per-pound-chewy-walmart-target-costco/post.html").read_text("utf-8")
    (out / "post.html").write_text(doc("post", f"<div class='top' id='top'><div class='wrap'>{lb(p)}<p class='crumb'><a href='/'>Home</a> / <a class='c' href='/p/all-guides.html'>Guides</a></p><h1>{esc(p['title'])}</h1><div class='byl'><span class='meta'>Published December 11, 2026</span></div></div></div><div class='wrap art'><article><div class='post-body'>{body}</div>{MORE}</article>{SIDE}</div>"), "utf-8")
    (out / "guides.html").write_text(doc("page", f"<div class='top'><div class='wrap'><h1>All Guides</h1></div></div><div class='wrap art wide'><article><div class='post-body'>{all_guides(ps)}</div></article></div>"), "utf-8")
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
