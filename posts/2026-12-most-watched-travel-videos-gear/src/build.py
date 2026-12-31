#!/usr/bin/env python3
"""Build posts/2026-12-most-watched-travel-videos-gear/post.html: 20 most-watched travel videos matched with gear, plus our own six videos.
  python posts/2026-12-most-watched-travel-videos-gear/src/build.py [--preview]
Video IDs come from src/videos.json (L1..L3, S1..S3), written by the upload step. View counts: src/top20.json (YouTube Data API, December 24, 2026)."""
import html, json, pathlib, sys, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent; POST = HERE.parent; ROOT = POST.parent.parent; sys.path.insert(0, str(ROOT / "scripts"))
import author, link_cards as LC
import travel_post as TP
PRE = "--preview" in sys.argv
IMG = "images" if PRE else f"https://actsb.github.io/claudefold/posts/{POST.name}/images"
V = json.loads((HERE / "videos.json").read_text(encoding="utf-8")) if (HERE / "videos.json").exists() else {}
T20 = json.loads((HERE / "top20.json").read_text(encoding="utf-8"))
TITLE = "20 of YouTube's Most-Watched Travel Videos and the Gear for Each"
DESC = "We matched 20 of YouTube's most-watched travel videos with the one item that solves each trip's problem: carry-on, long flight and national park gear."
S = lambda q: "https://www.amazon.com/s?k=" + urllib.parse.quote_plus(q) + "&tag=verdictpicks-20"
DP = lambda a: f"https://www.amazon.com/dp/{a}?tag=verdictpicks-20"
A = lambda u, t: f'<a href="{u}" style="color:#1B2A41;font-weight:600;"' + ("" if u.startswith(("/", "#")) else ' target="_blank" rel="noopener"') + f">{t}</a>"
# key: icon, pill, name, highlight, detail, link, label
GEAR = {
 1: ("cubes", "Not closing?", "Eagle Creek Pack-It compression cubes", "Squeezes the air out of soft clothes.", "Saves space, not weight. Two or three cubes are enough for one week of clothes.", S("eagle creek pack-it compression cube set")),
 2: ("case", "Carry-on", "Travelpro Maxlite 5 carry-on", "The 21-inch spinner is 23 x 14.5 x 9 in with the wheels.", "That is over the common 22 x 14 x 9 in limit on paper, at 5.4 lb. Measure before you buy any brand.", S("travelpro maxlite 5 carry on")),
 3: ("daypack", "Day bag", "A packable day bag", "Folds into its own pocket until you need it.", "Look for a chest-side zipper you can see in a crowd and a water bottle sleeve.", S("packable travel daypack")),
 4: ("scale", "Weighed cabins", "A digital luggage scale", "Useful when an airline weighs cabin bags.", "Singapore Airlines, for example, lists 7 kg (15.4 lb) in economy. Skip it if your airline sets no weight.", S("digital luggage scale")),
 5: ("stopper", "Laundry", "A flat rubber sink stopper", "Turns any hotel sink into a washing machine.", "Rick Steves travels with one. It covers drains of any size and packs flat.", S("travel rubber sink stopper flat drain")),
 6: ("bottles", "Liquids", "3.4 oz travel bottles in a clear quart bag", "The TSA limit is per container, not per bag.", "A half-empty 6 oz bottle still fails. Clear bottles make refills easy to check.", S("tsa approved travel bottles quart bag")),
 7: ("mask", "Cheapest upgrade", "Manta contoured sleep mask", "Deep eye cups, so nothing presses on your lids.", "First class sells darkness and a flat bed. This is the half you can bring.", S("manta sleep mask")),
 8: ("sock", "Over 4 hours", "Compression socks, 15 to 20 mmHg", "Buy by calf size, not shoe size.", "Mainly for people at higher clot risk. Ask your doctor first if you are pregnant, had recent surgery or ever had a clot.", S("compression socks 15-20 mmhg travel")),
 9: ("pillow", "Sleep", "Cabeau Evolution S3 neck pillow", "Straps to the headrest, so your head does not fall forward.", "CNN Underscored's top travel pillow when we checked. Bulky: clip it outside the bag.", S("cabeau evolution s3 travel pillow")),
 10: ("phones", "Noise", "Noise-canceling headphones or earbuds", "Best against a steady low hum, which is what an engine is.", 'They do less for voices. Models compared in our ' + A("/2026/09/best-wireless-earbuds-2026.html", "earbuds guide") + ".", S("noise cancelling headphones travel")),
 11: ("airfly", "Seat screen", "Twelve South AirFly Pro 2", "Plays the seat screen's sound in wireless earbuds.", "Plugs into the headphone jack. The maker lists 25+ hours of battery and two pairs at once.", S("twelve south airfly pro 2")),
 12: ("bank", "Cabin only", "Anker Nano Power Bank 30W (A1259)", "About 36 Wh, far under the 100 Wh limit.", 'Never in a checked bag. Airline limits and recalls: ' + A("/2026/12/power-bank-recalls-and-airline-rules.html", "power bank rules") + ".", S("anker nano power bank 30w built-in usb-c cable a1259")),
 13: ("lamp", "Buy this first", "Black Diamond Spot 400-R headlamp", "Both hands free, and your phone keeps its battery.", "Rechargeable, about 2.6 oz on CleverHiker's scale. Lock the switch before it goes in a pack.", S("black diamond spot 400-r headlamp")),
 14: ("station", "Van power", "Anker SOLIX C1000 Gen 2 power station", "Runs a fridge and laptops when you park.", 'For the car only: it can never fly. Compare sizes in our ' + A("/2026/09/best-portable-power-stations-2026.html", "power station guide") + ".", S("anker solix c1000 gen 2")),
 15: ("mount", "Every road trip", "iOttie Easy One Touch phone mount", "Keeps the map at eye level, not in your lap.", "Sticks to the dash or windshield. Some states limit where on the glass it can go.", DP("B076B27WP6")),
 16: ("tag", "Ten stops, one bag", "Apple AirTag (2nd generation)", "Shows an iPhone where your bag went.", 'Android phones need a different tracker. Details: ' + A("/2026/09/apple-airtag-2-review-2026.html", "AirTag 2 review") + ".", S("apple airtag 2nd generation")),
 17: ("bino", "Wildlife", "Nikon Prostaff P3 8x42 binoculars", "At 8x, an animal 100 yards off looks 12.5 yards away.", "Space.com recommends the P3. On a tight budget, OutdoorGearLab points to the Celestron Nature DX.", S("nikon prostaff p3 8x42 binoculars")),
 18: ("plugs", "Sleeper trains", "Soft foam ear plugs", "No battery, no charging, a few dollars a box.", "Trains blow the horn at crossings all night. Roll, insert, then hold for 20 seconds.", S("soft foam ear plugs for sleeping")),
 19: ("pump", "Cold mornings", "Fanttik X8 Apex tire inflator", "Tops up a low tire in a parking lot.", 'It does not fix a cut one. Alternatives: ' + A("/2026/10/best-portable-tire-inflator-2026.html", "tire inflator guide") + ".", DP("B09YD2D96V")),
 20: ("plug", "UK trips", "EPICKA TA-105 universal adapter", "US, UK, EU and Australian plugs in one block.", "It changes the plug, not the voltage. A US hair dryer can still burn out in a UK socket.", S("epicka universal travel adapter ta-105"))}
def views(n): return f"{n/1e6:.1f}M"
def table(a, b):
    r = "".join(f'<tr><td data-col="Video" style="padding:9px 12px;border-top:1px solid #ddd;"><strong>{x["n"]}.</strong> {A("https://www.youtube.com/watch?v=" + x["id"], html.escape(x["title"]))}<br><span class="vp-ch" style="font-size:14px;opacity:.75;">{html.escape(x["ch"])}</span></td><td data-col="Views" style="padding:9px 12px;border-top:1px solid #ddd;white-space:nowrap;">{views(x["views"])}</td><td data-col="The gear" style="padding:9px 12px;border-top:1px solid #ddd;">{x["gear"]}</td></tr>' for x in T20[a - 1:b])
    h = "".join(f'<th style="text-align:left;padding:9px 12px;background:#1B2A41;color:#fff;font-size:16px;">{c}</th>' for c in ("Video", "Views", "The gear"))
    return f'<div class="vp-gridwrap" style="overflow-x:auto;margin:1em 0 1.3em;"><table class="vp-grid vp-20" style="width:100%;border-collapse:collapse;font-size:16.5px;border:1px solid #ddd;"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'
def gear(a, b):
    out = []
    for n in range(a, b + 1):
        i, pill, name, hl, det, u = GEAR[n]
        out.append(LC.card(name, u, pill=pill, highlight=hl, detail=det, meta=f"For video no. {n} · checked December 2026"))
    return LC.grid(out)
def yt(k, title, short=False):
    v = V.get(k, k if len(k) == 11 else "")
    if not v: return f"<!-- video {k} -->"
    return f'<div style="max-width:{"330px" if short else "100%"};margin:1.2em auto;"><div style="position:relative;padding-top:{"177.78%" if short else "56.25%"};"><iframe src="https://www.youtube.com/embed/{v}" title="{html.escape(title)}" loading="lazy" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:10px;"></iframe></div></div>'
def two(k, title, txt):
    return f'<div style="display:flex;flex-wrap:wrap;gap:20px;align-items:center;margin:1.2em 0;"><div style="flex:0 1 300px;min-width:240px;margin:0 auto;">{yt(k, title, True)}</div><div style="flex:1 1 280px;">{txt}</div></div>'
p = lambda t: f'<p style="margin:0 0 1.1em;">{t}</p>'
h2 = lambda t, i="": f'<h2{" id=" + chr(34) + i + chr(34) if i else ""} style="color:#1B2A41;font-size:1.45em;line-height:1.3;margin:1.6em 0 .5em;">{t}</h2>'
ul = lambda *x: '<ul style="margin:0 0 1.1em;padding-left:22px;">' + "".join(f'<li style="margin-bottom:.45em;">{y}</li>' for y in x) + "</ul>"
box = lambda t: f'<div style="background:#F7FAF8;border-left:5px solid #1E8E5A;border-radius:8px;padding:12px 16px;margin:1.1em 0;">{t}</div>'
for x in T20: x["gear"] = GEAR[x["n"]][2]
src = {
 "pirg": "https://pirg.org/", "tsa": "https://www.tsa.gov/travel/security-screening/liquids-aerosols-gels-rule", "faa": "https://www.faa.gov/hazmat/packsafe/lithium-batteries",
 "cdc": "https://wwwnc.cdc.gov/travel/page/dvt", "yb": "https://www.cdc.gov/yellow-book/", "caa": "https://www.caa.co.uk/passengers-and-public/before-you-fly/am-i-fit-to-fly/", "yell": "https://www.nps.gov/yell/planyourvisit/safety.htm", "spray": "https://www.nps.gov/yell/planyourvisit/safety.htm",
 "grca": "https://www.nps.gov/grca/planyourvisit/hike-smart.htm", "sq": "https://www.singaporeair.com/en_UK/us/travel-info/baggage/cabin-baggage/", "steves": "https://www.ricksteves.com/travel-tips/packing-light"}
src.update(json.loads((HERE / "sources.json").read_text(encoding="utf-8")) if (HERE / "sources.json").exists() else {})
Z = lambda k, t: A(src[k], t)
FAQ = [
 ("Is a 21-inch suitcase always allowed as a carry-on?", "No. The common US limit is 22 x 14 x 9 inches including wheels and handles, and the number in a suitcase's name often leaves them out. The Travelpro Maxlite 5 21-inch spinner is 23 x 14.5 x 9 inches on the outside. Measure yours, packed."),
 ("What should I take out if my carry-on is checked at the gate?", "Power banks and any spare lithium batteries. The FAA says they must stay in the cabin with you, even when the bag is checked at the last minute."),
 ("Do compression socks help on long flights?", "Studies reviewed by the CDC suggest graduated compression stockings reduce clots that cause no symptoms on long flights. The overall risk is low, and guidelines recommend them mainly for people at higher risk on flights over six hours. If that may be you, ask your doctor before you fly."),
 ("How far should I stay from a bear or a bison?", "In Yellowstone, at least 100 yards from bears, wolves and cougars, and at least 25 yards from bison, elk and all other animals."),
 ("How did you count the most-watched videos?", "With 15 searches in YouTube's official data tool on December 24, 2026, set to the United States and English and sorted by views. YouTube does not publish how many of those views came from the US, so this is a list of videos that US searches lead to, not a list of what only Americans watched.")]
B = []
B.append(f'<p style="margin:0 0 1.2em;"><img src="{IMG}/cover.jpg" alt="{html.escape(TITLE)}: packed clothes, a view above the clouds and a traveler at sunset" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;display:block;" loading="eager"></p>')
B.append('<p style="font-size:1.25em;line-height:1.5;color:#1B2A41;font-weight:600;">Twenty of the most-watched travel videos on YouTube add up to about ' + f'{sum(x["views"] for x in T20)/1e6:.0f}' + ' million views, and most of them turn on the same three problems: a bag that does not fit, a flight that hurts, and a park that goes dark with no signal. If you buy one thing for each, make it compression cubes, a cupped eye mask and a headlamp. Below is every video, the one item that answers it, and three 5-minute videos of our own (plus three Shorts) with the rules behind them.</p>')
B.append("<!--more-->\n" + TP.STYLE.replace("</style>", LC.CSS + "@media (max-width:640px){.vp-post .vp-20 td:nth-child(2){display:inline-block;vertical-align:top;width:24%;box-sizing:border-box}.vp-post .vp-20 td:nth-child(3){display:inline-block;vertical-align:top;width:74%;box-sizing:border-box}.vp-post .vp-20 td:first-child a{color:#fff!important}}</style>"))
B.append(f'<p style="font-size:15px;color:#555;"><em>Checked December 24, 2026 · {author.BYLINE} · As an Amazon Associate I earn from qualifying purchases. Links marked (paid link) go to Amazon. We did not test these products ourselves: picks rest on maker specifications, published expert reviews and official rules, and nobody paid for a place here. The creators of the 20 videos have no connection to this page and did not recommend these products. An AI workflow helped draft the text and check sources.</em></p>')
B.append(box('<strong>Short on time?</strong> ' + A("#pack", "Packing light") + " · " + A("#fly", "Long flights") + " · " + A("#road", "Road trips and parks") + " · " + A("#first", "What to buy first") + " · " + A("#top", "The most-watched long video")))
B.append(h2("How we picked the 20"))
B.append(p("We ran 15 travel searches in YouTube's official data tool on December 24, 2026, set to the United States and English, and sorted by views. From 741 results we kept videos where a real piece of gear would change the trip, and no more than two per channel. YouTube does not say which country the views came from, so read this as what US searches lead to. The view counts will be higher by the time you read this."))
B.append(h2("Packing light: six videos, one suitcase", "pack")); B.append(table(1, 6))
B.append(p("Here is the part that surprises people. The number in a suitcase's name is often the shell alone. Delta, United and American publish 22 x 14 x 9 inches, wheels and handles included. A popular bag sold as 21-inch measures 23 inches on the outside, by its maker's own numbers. If it fails the sizer, " + A("https://pirg.org/newjersey/center/resources/checking-bags-on-a-flight-how-much-does-my-airline-charge/", "U.S. PIRG") + " found most airlines charging $45 to $50 for a first checked bag in November 2026."))
B.append(p("<strong>Our 5-minute video</strong> walks through the size rule, the outfit math for two weeks, the sink-laundry trick and the gate-check trap."))
B.append(yt("L1", "One Carry-On for 2 Weeks: size rules, packing math, gear"))
B.append(two("S1", "Your 21-inch carry-on can measure 23 inches", p("<strong>The 20-second version.</strong> Push the handle down, stand the bag against a wall and measure from the floor to the top. Do it packed: an open expansion zipper adds depth.") + p("Two weeks needs no more clothes than one. " + Z("steves", "Rick Steves") + " packs the same bag for three weeks or three months, and washes in the sink. Five tops and two bottoms already make ten outfits.")))
B.append("<h3 style=\"color:#1B2A41;font-size:1.15em;margin:1.2em 0 .4em;\">The gear for videos 1 to 6</h3>"); B.append(gear(1, 6))
B.append(h2("Long flights: six videos, one economy seat", "fly")); B.append(table(7, 12))
B.append(p("Nobody can sell you the first class suite from video no. 7. But only a few things make a long flight hurt: stillness, dry air, noise, and a head that falls forward. Each has a cheap answer."))
B.append(ul("<strong>Legs.</strong> The " + Z("cdc", "CDC") + " suggests walking every two to three hours and flexing your feet in the seat. Its Yellow Book puts clot risk on flights over four hours at roughly 1 in 4,600 to 1 in 6,000. Low, but walking is free.", "<strong>Eyes.</strong> The UK's " + Z("caa", "aviation authority (archived page)") + " says cabin humidity is about 20%, against 40 to 70% in most buildings. Take contact lenses out before you sleep.", "<strong>Batteries.</strong> The " + Z("faa", "FAA") + " wants power banks and spare lithium batteries in the cabin, never in a checked bag. Up to 100 Wh needs no approval. Southwest has allowed one per customer since April 20, 2026."))
B.append(yt("L2", "10+ Hours in Economy: what actually helps"))
B.append(two("S2", "Never hand over your bag at the gate before you do this", p("<strong>The gate-check trap.</strong> The flight is full, the agent offers to check your carry-on for free, and your power bank is at the bottom. Take it out first.") + p("The fix is one small pouch at the very top of the bag: power bank, passport, medicine, keys.")))
B.append("<h3 style=\"color:#1B2A41;font-size:1.15em;margin:1.2em 0 .4em;\">The gear for videos 7 to 12</h3>"); B.append(gear(7, 12))
B.append(h2("Road trips, trains and parks: eight videos", "road")); B.append(table(13, 20))
B.append(p("Most road trips fail over small things: water, a dead phone, a closed gate. The numbers worth knowing before a national park trip:"))
B.append(ul("<strong>100 yards</strong> from bears, wolves and cougars, <strong>25 yards</strong> from bison and everything else (" + Z("yell", "Yellowstone") + "). The park says bears run up to 40 feet per second. At that speed a football field takes 7.5 seconds.", "<strong>One third down, two thirds up.</strong> How the " + Z("grca", "Grand Canyon") + " rangers split hiking time. In summer the park says to " + A("https://www.nps.gov/grca/planyourvisit/hike-smart.htm", "stay off hard trails from 10 a.m. to 4 p.m."), "<strong>$80 or $250.</strong> The annual park pass for US residents and for visitors from abroad. Without the $250 pass, 11 of the busiest parks add $100 for each visitor 16 or older. Yellowstone alone is " + A("https://www.nps.gov/yell/planyourvisit/fees.htm", "$35 per car") + " for seven days, so three parks at that price cover the resident pass. From January 2027 the $250 pass no longer covers the $100 nonresident fee on commercial bus tours.", "<strong>No signal.</strong> Save the park in the National Park Service app on hotel wifi the night before."))
B.append(yt("L3", "National Park Road Trip: 7 things to know before you go"))
B.append(two("S3", "How fast can a bear cross a football field?", p("<strong>Seven and a half seconds.</strong> That is why the distance is 100 yards, and why binoculars belong on this list and a longer selfie stick does not.") + p(Z("spray", "Bear spray") + " cannot go on a plane. Buy or rent it near the park, one can per person, and carry it where you can reach it.")))
B.append("<h3 style=\"color:#1B2A41;font-size:1.15em;margin:1.2em 0 .4em;\">The gear for videos 13 to 20</h3>"); B.append(gear(13, 20))
B.append(h2("What to buy first, and what to skip", "first"))
rows = [("Any flight", "Cupped eye mask, foam ear plugs", "The $200 headphones, until you know you will fly often"), ("Two weeks, carry-on only", "Compression cubes, sink stopper", "A new suitcase, if yours passes the tape measure"), ("Flight over 8 hours", "Neck pillow with straps, a cupped mask", "Inflatable footrests: some airlines do not allow them"), ("National parks", "Headlamp, water bottle, 8x42 binoculars", "Bear spray from home: it cannot fly"), ("Long drive", "Phone mount, tire inflator", "A power station, unless you sleep in the car")]
B.append('<div class="vp-gridwrap" style="overflow-x:auto;margin:1em 0 1.3em;"><table class="vp-grid" style="width:100%;border-collapse:collapse;font-size:17px;border:1px solid #ddd;"><thead><tr>' + "".join(f'<th style="text-align:left;padding:10px 12px;background:#1B2A41;color:#fff;font-size:16px;">{c}</th>' for c in ("Your trip", "Buy first", "Skip for now")) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f'<td data-col="{c}" style="padding:10px 12px;border-top:1px solid #ddd;vertical-align:top;{"font-weight:700;color:#1B2A41;" if j == 0 else ""}">{t}</td>' for j, (c, t) in enumerate(zip(("Your trip", "Buy first", "Skip for now"), r))) + "</tr>" for r in rows) + "</tbody></table></div>")
B.append(p("Two weak spots in our own list. A strapped pillow is bulky, and many people try one and still cannot sleep upright. And compression cubes make it easy to pack ten pounds too much, because the bag still closes."))
B.append(h2("Questions people ask"))
for q, a in FAQ: B.append(f'<h3 style="color:#1B2A41;font-size:1.12em;margin:1.1em 0 .3em;">{q}</h3>{p(a)}')
m = max((x for x in T20 if x["short"] is False), key=lambda x: x["views"])
B.append(h2("One for the couch: the most-watched long video on the list", "top"))
B.append(p(f'If you watch only one of the 20, start with the biggest. "{html.escape(m["title"])}" by {html.escape(m["ch"])} had {views(m["views"])} views on December 24, 2026, the most of any video here. It is their work, not ours, and it plays from their channel.'))
B.append(yt(m["id"], m["title"]))
B.append(h2("Guides that go deeper"))
idx = json.loads((ROOT / "brand" / "site-index.json").read_text(encoding="utf-8")); idx = idx["posts"] if isinstance(idx, dict) else idx; by = {x["key"]: x for x in idx}
import re
pk = next(x for x in idx if "power-bank-recalls" in x["url"]) if any("power-bank-recalls" in x["url"] for x in idx) else None
B.append(LC.guide_grid([x for x in (pk, by.get("tire-inflator"), by.get("airtag"), by.get("power-stations")) if x]))
B.append('<p style="font-size:15px;color:#555;">Film credits: park and wildlife footage by the National Park Service (public domain; the Park Service does not endorse this page). Airport, packing and road footage from Mixkit under its free license. The narration is a synthetic voice and the music was made by our own script. Rules and fees change: check the official page before you go.</p>')
ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": TITLE, "description": DESC, "image": [f"https://actsb.github.io/claudefold/posts/{POST.name}/images/cover.jpg"], "datePublished": "2026-12-24", "dateModified": "2026-12-24", "author": author.PERSON, "publisher": {"@type": "Organization", "name": "Verdict Picks", "url": "https://acts39.blogspot.com/"}, "inLanguage": "en-US"},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
doc = '<div class="vp-post" style="font-size:19px;line-height:1.6;color:#222;">\n' + "\n".join(B) + "\n" + "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + "\n</div>\n"
(POST / "post.html").write_text(doc, encoding="utf-8") if not PRE else (POST / "preview.html").write_text(f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><body style="margin:0 auto;max-width:760px;padding:12px;font-family:Arial"><h1>{TITLE}</h1>{doc}', encoding="utf-8")
print(TITLE, len(TITLE), len(DESC), "videos:", V)
