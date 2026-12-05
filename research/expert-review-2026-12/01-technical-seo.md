# 01: Technical and on-page SEO review (2026-12-05)

**Reviewer lens:** technical and on-page SEO (Google Search, Blogger). It covers what was applied today (titles, verdict box, favorites link, About JSON-LD), the live head and meta tags, the sitemap, and the internal link graph. It also checks the owner's proposals A (internal linking) and B (anchor text).

**Method**
* **Live pages:** I fetched all 48 live posts, the 14 static pages, `sitemap.xml`, `sitemap-pages.xml`, `robots.txt` and the Atom feed with curl on 2026-12-05, between 11:40 and 12:05 UTC.
* **Layout:** I rendered four of the eight posts in Playwright at 390×844 and 1366×768 and measured where elements sit and which element is the LCP.
* **Link graph:** I parsed every `posts/*/post.html` and `brand/pages/*.html` with HTML comments stripped (the publisher strips them as well) and classified each internal link as one of three kinds:
  * **prose:** a link inside a sentence;
  * **card:** an editorial guide card or link-card list placed in the body;
  * **More guides:** the auto-injected `#more-guides` block.
* **Repo state moved during the review.** It was re-baselined at HEAD `0252ff0` (11:52 UTC). The fact-check commit `bcce4af` and later commits changed five titles, the verdict-box text, the Follow page, two hubs and the Roborock links. Findings that those commits already fixed are marked **(fixed today)** and are not ranked.

---

## Ranked findings

| # | Severity | Finding | Where |
|---|---|---|---|
| B1 | **BLOCKER** | Live search descriptions show an Amazon star rating, an Amazon review count and an Amazon price | Live `<meta name="description">` on the Levoit and AirTag posts |
| B2 | **BLOCKER** | The Best Sellers hub sends 6 links to two 404 URLs (Kindle and TV guides) | `brand/pages/hub-best-sellers.html:90,93`; live `/p/best-sellers.html` |
| M1 | MAJOR | All 8 retitled posts drop out of `site_index.build_index()`. The next `--inject` or `--hub` run removes them from every "More guides" block | `scripts/site_index.py:52-60` and `daily/search-descriptions.md` headings |
| M2 | MAJOR | The new titles are 87 to 123 characters (7 of 8 are 100 or more). The head query falls past the visible ~60 characters on 3 of them, and the KitchenAid and Alexa+ titles read like model lists | `scripts/publish_blogger.py:265,287,302,338,353,367,375,383` |
| M3 | MAJOR | "More guides" picks off-topic posts site-wide because the label "Comparison" counts as a topic | `scripts/site_index.py:20,76-85` |
| M4 | MAJOR | 17 of 48 posts have no inbound prose link from another post. 2 posts (SAD lamps, AI video) have no inbound link of any kind from any post. All 8 posts improved today are among the 17 | Graph below; `daily/README.md:10,49` |
| M5 | MAJOR | Blogger's author entity is "Ubuntu" on every page (sidebar Profile widget with `rel=author`, and BlogPosting JSON-LD). This conflicts with our Article author, Prof. H | Live, every page |
| M6 | MAJOR | 36 of 48 posts, including all 8 improved today, have no `<meta name="description">`. Their `og:description` falls back to the blog description, "distills thousands of Amazon reviews" | Live; see also 02-ai-search and 04-legal-trust-pages |
| M7 | MAJOR | The proposed hub pages have one- or two-word `<title>`s ("Price Check", "Recall Check", "Robot Vacuums") and no meta description | Live `/p/*.html` |
| m1 | MINOR | The Article JSON-LD `headline` still has the old short name, and there are two conflicting `dateModified` values | `scripts/seo_layer.py:69-70` |
| m2 | MINOR | The verdict box is not visible in the first screen. It sits at y≈1,770 to 2,460 px on a phone, and pick plus price repeat four times before the first H2 | 8 posts |
| m3 | MINOR | The "Jump to the comparison ↓" button lands on a non-comparison section in 3 posts | `brand/verdict-boxes.json:60,99,20` |
| m4 | MINOR | The favorites link is on 8 of 48 live posts and is the last element of the page (y≈51,000 to 57,000 px on a phone) | `scripts/publish_blogger.py:477-486` |
| m5 | MINOR | Guide-card thumbnails link with `alt=""` (315 empty-anchor links). The text CTA "Read the guide" is generic (315 links) | `scripts/link_cards.py:171,175` |
| m6 | MINOR | The `black-friday-2026-best-sellers` entry in POSTS has no `"url"`, so it is matched by title only | `scripts/publish_blogger.py:358-363` |
| m7 | MINOR | The post title is an `<h3>`; the only `<h1>` is the blog name. `twitter:card` and `max-image-preview:large` are missing. `robots.txt` does not list `sitemap-pages.xml` | Theme (pending since Oct, `research/search-ai-visibility-2026-12.md` §1) |
| m8 | MINOR | The AI-video post is off-cluster and has no links in from any post | `posts/2026-09-claude-higgsfield-mcp-ai-video` |

**Fixed today (verified at HEAD `0252ff0`, not ranked):**
* The KitchenAid title now names the top pick K45SS.
* The CREAMi title now includes the NC601.
* The Alexa+ title no longer says "Nest".
* The SAD title keeps "at the Maker's Distance".
* The Follow page names both YouTube channels.
* The Roborock search links keep the `+` (`%2B`).
* The verdict box shows the paid-link line above its button.

---

## B1. Live search descriptions with Amazon ratings, review counts and prices (BLOCKER)

The Blogger "Search description" field is typed by hand, and these values were set in September. They are live as `<meta name="description">` and `og:description`:

| Post | Live description (fetched 2026-12-05) | Problem |
|---|---|---|
| `/2026/09/levoit-core-300p-review-2026.html` | "Levoit Core 300-P review: **4.7 stars, 108,000+ reviews**. Who it is for…" | An Amazon star rating and review count, shown in Google's snippet |
| `/2026/09/apple-airtag-2-review-2026.html` | "…**$79 for four at Amazon's record low**…" | An Amazon price, with no date |
| `/2026/09/best-pet-products-on-amazon-2026.html` | "…ChomChom Roller (**$25**), Neakasa P1 Pro (**$85**), Litter-Robot 4 (**$699**)…" | Prices with no store and no date (title says "on Amazon") |
| `/2026/09/owala-freesip-review-2026.html` | "…made it **Amazon's #1 bottle**… when it's **$24**…" | An Amazon rank claim and an unattributed price |

**Fix (owner, 5 minutes; the API cannot set this field):** in Blogger, open each post, go to Post settings → Search description, and paste the text already prepared in `daily/search-descriptions.md`:
* Levoit: line 299.
* AirTag: line 40: "AirTag 2 4-pack review: 85 dB loud, $89.99 at Target Dec 1 vs $99 list…"
* Pets: line 323.
* Owala: line 26.

Then re-fetch each page and confirm the new description is live. Do these four first, before the rest of the backlog (M6).

## B2. Best Sellers hub links to two URLs that return 404 (BLOCKER)

`brand/pages/hub-best-sellers.html:90` (Kindle card) and `:93` (TV card) each link three times, from the image, the title and the CTA, to URLs that do not exist. Live `/p/best-sellers.html` carries the same 6 links (curl: HTTP 404 for both):

| Linked | Real URL (`scripts/publish_blogger.py`, sitemap) |
|---|---|
| `/2026/11/kindle-vs-paperwhite-vs-colorsoft-vs-kobo-2026.html` | `/2026/11/kindle-vs-paperwhite-vs-colorsoft-vs.html` |
| `/2026/11/tvs-with-the-fewest-ai-features-2026.html` | `/2026/11/tvs-with-fewest-ai-features-2026.html` |

**Fix:** replace both strings in `hub-best-sellers.html` and publish with `--page "Best Sellers"`. Then add this check to `scripts/site_index.py` (or to `check_post.py`) so a hand-typed URL cannot ship again:

```python
def check_page_links():
    known = {P["url"].replace(LC.SITE, "") for P in publisher_posts().values() if P.get("url")}
    bad = []
    for f in (ROOT / "brand" / "pages").glob("*.html"):
        t = re.sub(r"<!--.*?-->", "", f.read_text(encoding="utf-8"), flags=re.S)
        bad += [f"{f.name}: {h}" for h in sorted(set(re.findall(r'href="(?:https://acts39\.blogspot\.com)?(/20\d\d/\d\d/[^"#?]+)"', t))) if h not in known]
    if bad: raise SystemExit("unknown post URLs:\n" + "\n".join(bad))
```

This check needs m6 fixed first, because the Black Friday best-sellers entry has no `url`.

The other internal URLs I checked all return 200: 71 distinct targets across posts and pages, comments stripped.

## M1. The retitle silently removes the 8 posts from the site index

`build_index()` matches a post to its search description by exact title (`site_index.py:54` keys `live` by the `## <title>` heading; `:59` `if P["title"] in live`). The headings in `daily/search-descriptions.md` still carry the pre-retitle titles (lines 13, 29, 43, 55, 79, 114, 128, 149). Today `build_index()` returns 40 posts. Missing are `jump-starter-sizes, smart-speakers-alexa-plus, doorbell-no-subscription, robot-vacuums-no-camera, kitchenaid-mixers, ninja-creami-models, humidifier-distilled-water-cost, sad-lamps-10000-lux`. I verified this by importing the module read-only.

The next `site_index.py --inject` would delete these 8 posts from every "More guides" block. They currently receive 2 to 13 such links each. That would undo the only inbound links several of them have (see M4).

**Fix:** match by URL, which never changes on a retitle:

```python
    live = {}
    for m in re.finditer(r"^## ([^\n]+)\n+(https://\S+)\n+```text\n(.+?)\n```", text, re.M | re.S):
        live[m.group(2).strip()] = m.group(3).strip()            # keyed by URL: a retitle never drops a post
    ...
    for key, P in reversed(list(publisher_posts().items())):
        url = P.get("url") or cfg.get(pathlib.Path(P["dir"]).name, {}).get("url", "")
        if url in live:
            e = {"key": key, "title": P["title"], "url": url, "description": live[url], "labels": P["labels"], "dir": P["dir"]}
```

Also update the 8 headings in `search-descriptions.md` to the current titles. The owner works from that file.

## M2. Title length and the "model list" effect

Current lengths (`publish_blogger.py`, live `<title>` identical):

| Post | Characters | What a phone or desktop SERP shows (≈600 px) |
|---|---|---|
| NOCO sizes | 101 | "NOCO GB40 vs GB50 vs GOOLOO (2026): Which Jump Starter for …" |
| Alexa+ | 123 | "Alexa+ Costs $719.64 Over 3 Years Without Prime: Echo vs Ho…" |
| Doorbells | 114 | "eufy E340 vs Aqara G410 vs Tapo D225 vs Reolink (2026): No-…" (head term "video doorbell without subscription" is not visible) |
| Robot vacuums | 87 | "Roborock Q10 S5+ vs Q7 M5+ vs Tapo RV30 Max Plus: Robot Vac…" (head term cut) |
| KitchenAid | 117 | 6 model identifiers (K45SS, KSM150, Mini, KSM55, KSM96, KSM97) |
| CREAMi | 100 | 4 model numbers |
| Humidifier | 114 | |
| SAD lamps | 122 | |

* **Rewrites:** Google rewrites long titles more often, so the carefully verified wording may not be what searchers see. The repo's own research set "decisive number in the first 60 characters" and a 60 to 75 rule (`research/search-ai-visibility-2026-12.md` §15).
* **Stuffing risk:** low, because "X vs Y" titles are normal for comparisons. But six model codes in one title reads like a list.
* **Churn:** five of the eight titles changed twice today. Change them once more at most, on each post's next improve day, and keep the current title in `aliases`.

**Proposed titles.** Each keeps the owner's rule (model numbers or the proven dollar figure first, no store price, nothing not in the post). Each puts the search phrase inside about 80 characters:

```text
NOCO GB40 vs GB50 vs GB70 vs GOOLOO (2026): Which Jump Starter Size for Your Engine                (83)
Alexa+ Costs $719.64 Over 3 Years Without Prime: Echo vs HomePod mini 2 vs Sonos Era 100 SL        (92)
eufy E340 vs Ring 3-Year Cost: Video Doorbells Without a Subscription (2026)                       (76)
Robot Vacuums Without a Camera (2026): Roborock Q10 S5+ vs Q7 M5+ vs Tapo RV30 Max Plus             (87)
KitchenAid Classic K45SS vs Artisan KSM150 vs Mini (2026): Real Bowl Size                         (73)
Ninja CREAMi NC301 vs NC601 XL vs NC701 Swirl (2026): The Pints Don't Fit                           (73)
Humidifier Distilled Water Cost (2026): $26 to $130 a Month for a 6-Liter Ultrasonic               (84)
10,000 Lux SAD Lamps: Only 7 of 24 Reached It at the Maker's Distance (2019 Lab Test)              (85)
```

* **Where the dropped models go:** the H2s, the intro and the search description: KSM55, KSM96/KSM97, NC501, Aqara G410, Tapo D225, Reolink, Google Home Speaker, and Carex Classic Plus at 13 inches.
* **SAD title:** the version above dates the 24-device test (2019), which the current title leaves undated (09-fact-check item 9c).
* **Two titles worth testing:** for the robot-vacuum and doorbell posts, compare clicks in Search Console over 28 days after the change.

## M3. "More guides" is off-topic because "Comparison" counts as a topic

`site_index.related()` scores by shared labels and excludes only `GENERIC` (`site_index.py:20`). "Comparison", "Price Check", "Gift Ideas", "Tech Gifts", "Black Friday" and "Deals" are not in `GENERIC`. Every comparison post therefore ties with every other, and the newest wins. Read-only run at HEAD:

| Post or page | More guides it gets today |
|---|---|
| NOCO GB40 vs GB50 (car) | Pixel AI bundles, Kindle, heated pad cost, smart TVs |
| SAD lamps | hand-warmer recalls, Pixel AI bundles, Kindle, heated pad cost |
| Smart Glasses hub (live) | tire inflator, dog bed, Instant Pot models, NOCO sizes, thermometer, winter car kit |
| Power Stations hub / Earbuds hub | thermometer, Instant Pot models, tire inflator… |

**Fix (one line):** add these labels to `GENERIC`:

```python
GENERIC = {..., "comparison", "price check", "gift ideas", "gift guide", "tech gifts", "black friday", "cyber monday", "deals", "hosting"}
```

With this change, my simulation gives the NOCO sizes post winter car kit, tire inflator, Black Friday tech and car, and car gifts. It gives the heated-pad post heated-blanket recalls, humidifier, Dreo and Bedsure.

Then add a same-cluster fallback (`daily/queue.json` `"cluster"`) for posts with no shared topic, instead of "newest". Add the four expired Black Friday posts to `ENDED`.

**Rollout:** run `--inject`, but publish each post only on its own improve day. Do not republish all 48 at once (`daily/README.md:50`).

## M4. Orphans and the internal-link plan

### What the graph says (repo, comments stripped; live graph matches)

* **True orphans** (no inbound link from any post or page): **none**. Every post is on Best Sellers, except Kindle and TV, whose Best Sellers links are broken (B2) and survive only through Price Check and the Toon page.
* **No inbound link from any post** (prose, card or More guides): **`sad-lamps-10000-lux`**, **`aivideo`**.
* **No prose or editorial-card link from any post** (only the auto block): add `meat-thermometer`, `ninja-creami-models` and `black-friday-2026-best-sellers` to the two above.
* **No prose link from any post (17):**
  * prime-days, aivideo, levoit300, thanksgiving-hosting
  * gifts-car-lovers, gifts-under-50
  * instant-pot-models, meat-thermometer, tire-inflator
  * smart-speakers-alexa-plus, kindle-models, hand-warmer-recalls
  * kitchenaid-mixers, black-friday-2026-best-sellers, ninja-creami-models
  * humidifier-distilled-water-cost, sad-lamps-10000-lux
* **Why:** the README asks for 2 to 3 contextual links to and from newer posts only on improve days (`daily/README.md:49`). Nothing adds links *into* a post on the day it is published, so each new post starts as a contextual orphan.
* **Mentioned but not linked** (my scan: the target's main product named 3 or more times in another post's body, with no prose or card link):

| Source post | Mentions | Target post with no link |
|---|---|---|
| thanksgiving-hosting | 30× ThermoPop/Thermapen | meat-thermometer |
| **gifts-under-50** (top pick is the ThermoPop 2) | 27× | meat-thermometer |
| **fake-deal-check** ("KitchenAid Artisan KSM150 'reg $499.99'") | 16× | kitchenaid-mixers |
| glasses ("No camera at all: Even Realities G2") | 16× | robot-vacuums-no-camera |
| **gifts-car-lovers** ("Which cordless tire inflator should you give?") | 3×, plus an H2 | tire-inflator |

### The plan: 26 contextual links, by cluster and season

Each row gives one sentence to add in the named H2 section of the source's `src/00-easy.html`, with the anchor in brackets. Every number in a sentence is already in the target post with its source.
* **Limits:** at most 3 new links per source post, never in the 40 to 60-word answer paragraph under an H2 (README:120), and at most 2 links per sentence.
* **Rollout:** rebuild and republish only the posts you touch, cluster by cluster: **winter first (by Dec 12)**, then car, kitchen and gifts, then privacy and tech.

**Winter and comfort** (the proposal A triangle humidifier ↔ heat cost ↔ SAD lamp, plus recalls):

| # | Source → target | Section | Sentence (anchor in brackets) |
|---|---|---|---|
| 1 | heating-cost-per-night → sad-lamps-10000-lux | "Which product should you buy?" | If the dark mornings are the hard part of winter, see [how far a 10,000-lux SAD lamp must sit from your face]: in a 2019 Yale-led test only 7 of 24 devices reached it at their makers' distance. |
| 2 | heating-cost-per-night → humidifier-distilled-water-cost | "What's the catch?" | If you also run a humidifier, price the water first: [distilled water costs $26 to $130 a month in a 6-liter ultrasonic]. |
| 3 | humidifier-distilled-water-cost → sad-lamps-10000-lux | `#when` | The other winter buy people make in the same weeks is a light box; [check the distance a SAD lamp needs before you buy one]. |
| 4 | sad-lamps-10000-lux → heating-cost-per-night | `#when` | For the heating bill, our [cost-per-night comparison of a heated mattress pad and a 1,500 W space heater] uses your state's electricity price. (Turns today's card-only link into prose.) |
| 5 | heated-blanket-recalls → hand-warmer-recalls | "Is my heated blanket recalled? How do you check?" | Rechargeable hand warmers had their own 2026 recalls: [the 8 hand-warmer model numbers to check before you charge one]. |
| 6 | winter-car-kit → hand-warmer-recalls | "What is overkill in a winter car kit?" (after "a wool blanket and hand warmers are the safer way") | If yours are rechargeable, [check the model number against the 2026 hand-warmer recalls]. |
| 7 | robot-vacuums → levoit300 | The bags vs bagless paragraph ("if anyone in the house has allergies, bags are the better trade") | For the dust that stays in the air, see [what the Levoit Core 300-P costs in filters]. |

**Car** (the triangle NOCO ↔ tire inflator ↔ winter kit):

| # | Source → target | Section | Sentence |
|---|---|---|---|
| 8 | gifts-car-lovers → tire-inflator | "Which cordless tire inflator should you give?" | The fill-time tests and the bare-tool trap are in our [cordless tire inflator comparison]. |
| 9 | winter-car-kit → tire-inflator | "What are the six winter-kit buys we would make?" | [Which cordless tire inflator to keep in the trunk] (turns a card-only link into prose). |
| 10 | noco-gb40 → jump-starter-sizes | `#picker` "Who is the NOCO GB40 for…" | Skip it for gas engines over 6.0L or diesels over 3.0L: [NOCO GB40 vs GB50 vs GB70 engine ratings]. |
| 11 | noco-gb40 → gifts-car-lovers | "Should you buy it now or wait…" | It is also the top pick in our [gifts for car lovers]. |
| 12 | tire-inflator → jump-starter-sizes | "When should you buy?" | The other cordless tool for a cold morning: [which jump starter size fits your engine]. |
| 13 | jump-starter-sizes → tire-inflator | "Where should you buy it, and when?" | [Cordless tire inflators that fill a tire without a tool battery] go in the same trunk bag. |

**Kitchen and gifts** (all four kitchen posts below currently have 0 prose inbound):

| # | Source → target | Section | Sentence |
|---|---|---|---|
| 14 | gifts-under-50 → meat-thermometer | "Why is the ThermoPop 2 our top pick?" | How it compares with the pricier Thermapen ONE: [ThermoPop 2 vs Thermapen ONE vs ThermoPro]. |
| 15 | thanksgiving-hosting → meat-thermometer | Its thermometer section | Speed and accuracy side by side: [our instant-read thermometer comparison]. |
| 16 | fake-deal-check → kitchenaid-mixers | "Which model-number traps catch people?" | KitchenAid's KSM96 and KSM97 sit beside the Classic at the same price: [KitchenAid Classic K45SS vs Artisan KSM150 model-number traps]. |
| 17 | fake-deal-check → ninja-creami-models | Same section | Walmart's NC300WMWH is a 5-in-1, not [the Ninja CREAMi NC301 the testers reviewed]. |
| 18 | kitchenaid-mixers → ninja-creami-models | `#traps` | Ninja has the same problem with pints that do not fit: [CREAMi NC301 vs NC601 vs NC701 pint sizes]. |
| 19 | ninja-creami-models → kitchenaid-mixers | `#traps` | KitchenAid's version is [the KSM96/KSM97 look-alikes next to the Classic]. (Card-only today.) |
| 20 | instant-pot-duo → instant-pot-models | `#picker` "Who is the Instant Pot Duo for…" | Choosing between models? [Instant Pot Duo vs Duo Plus vs Rio: what actually differs]. |
| 21 | owala → gifts-under-50 | `#buy-now` | The FreeSip is one of our [useful gifts under $50]. (Owala is in that guide; check the size named there.) |

**Privacy and tech** (the triangle robot no-camera ↔ doorbell ↔ Alexa+ speakers, plus the Kindle):

| # | Source → target | Section | Sentence |
|---|---|---|---|
| 22 | robot-vacuums-no-camera → smart-speakers-alexa-plus | `#privacy` | The speaker on the counter raises the same question: [what each smart speaker records, and what Alexa+ costs without Prime]. |
| 23 | smart-speakers-alexa-plus → robot-vacuums-no-camera | `#records` | On the floor, the equivalent is [a LiDAR robot vacuum without an RGB camera]. |
| 24 | smart-speakers-alexa-plus → doorbell-no-subscription | `#cost` | Doorbells have the same fee problem: [Ring with the cheapest plan is $189.96 over three years; the eufy E340 records with no plan]. (More guides only today.) |
| 25 | doorbell-no-subscription → smart-speakers-alexa-plus | `#cost` | [Alexa+ is $719.64 over three years without Prime], at $19.99 a month. (Card-only today.) |
| 26 | smart-tv-privacy → kindle-models | "What is the catch?" | The Kindle has the same issue: [which Kindle AI features you cannot switch off, and what removing ads costs]. |

**Do not link into these:**
* **Expired Black Friday and Prime posts** (4 posts): the expired Black Friday Home & Kitchen post already receives the most card links (14), so link equity is pooling in dead pages (same finding in 10-strategy-data).
* **`aivideo`** (see m8).

**Make it a publish-day rule.** Add to `daily/README.md` §5:

> On publish day, add the new guide to two older same-cluster posts (one sentence each, descriptive anchor) and republish those two.

Back it with a check in `scripts/site_index.py`:

```python
def inbound_report(minimum=2):
    """Posts with fewer than `minimum` prose or card links from other posts (the More guides block does not count)."""
    import collections
    posts = publisher_posts()
    by_path = {P["url"].replace(LC.SITE, ""): k for k, P in posts.items() if P.get("url")}
    inbound = collections.defaultdict(set)
    for k, P in posts.items():
        t = (ROOT / P["dir"] / "post.html").read_text(encoding="utf-8")
        t = BLOCK_RE.sub("", re.sub(r"<!--(?!/more-guides).*?-->", "", t, flags=re.S))
        for h in re.findall(r'href="(?:https://acts39\.blogspot\.com)?(/20\d\d/\d\d/[^"#?]+)"', t):
            if by_path.get(h) and by_path[h] != k:
                inbound[by_path[h]].add(k)
    return {k: sorted(inbound[k]) for k in posts if len(inbound[k]) < minimum and k not in ENDED}
```

## M5. "Ubuntu" is Blogger's author on every page

Live on every post and page:
* the sidebar Profile widget shows the name "Ubuntu", with `rel='author'` links to `blogger.com/profile/00790817791661541818`;
* Blogger's own BlogPosting JSON-LD says `"author": {"@type":"Person","name":"Ubuntu"}` and `"publisher": {"name":"Blogger"}`. On the About page it calls the About page itself a BlogPosting by "Ubuntu".

Our body JSON-LD says Prof. H. This conflicts with the Person entity added to About today.

**Fix (owner, 2 minutes):** blogger.com → profile icon → Manage Blogger profile → Display name: `Prof. H`. One change fixes both the widget and the BlogPosting author. If the owner prefers not to, remove the Profile gadget in Layout instead. 02-ai-search covers the same item.

## M6. No search description on 36 posts, including all 8 improved today

* **Current state:** 12 of 48 live posts have a `<meta name="description">`. None of today's 8 posts has one. Their share cards and Bing snippets fall back to the blog description: "Verdict Picks compares every brand, distills thousands of Amazon reviews, and tells you exactly which product to buy…". The home page `<meta name="description">` says the same.
* **Why it matters:** that sentence contradicts the method (`daily/README.md` §3: Amazon reviews must not shape the page). 04-legal-trust-pages gives the replacement text.
* **Fix:**
  1. First change Settings → Description, because one edit fixes 36 share cards.
  2. Then paste the 8 texts from `daily/search-descriptions.md` (lines 18, 32, 46, 60, 83, 118, 132, 153).
  3. Re-check the doorbell text (line 118, "Ring is $39.99…"). It needs its store ("at Target and ring.com, Nov 2026"), as the post has it.

## M7. Hub and tool pages have weak titles and no descriptions

Live `<title>`s are "Price Check", "Recall Check", "Robot Vacuums", "Smart Glasses", "Best Sellers" and "Verdict Picks Toon". All 14 pages lack a meta description. Proposal A wants these as link hubs, but nothing on them tells Google what they rank for.

Blogger uses the page title as the nav-tab label, so keep the short titles and fix two other things:
1. **Theme** (Edit HTML; replace the `<title>` line):
   ```xml
   <title><b:if cond='data:view.isPage'><data:view.title.escaped/> | Verdict Picks: model-number checks<b:else/><data:view.title.escaped/></b:if></title>
   ```
2. **Page search descriptions** (Pages → page → Search description), for example:
   * **Recall Check:** "Is your product recalled? 2026 CPSC recalls for heaters, heated blankets, hand warmers, chargers and more, by model number, updated weekly."
   * **Price Check:** "The price that makes each pick a good buy: dated prices at Target, Walmart, Best Buy and maker stores, good and great price lines."

Both are under 150 characters. Check the Recall Check count against the page before pasting.

---

## Minor findings

* **m1. Article JSON-LD.** `seo_layer.py:70` sets `"headline": cfg["list_name"]`, so it reads "Ninja CREAMi vs Deluxe vs Swirl" while `<title>`, `og:title` and Blogger's BlogPosting say "Ninja CREAMi NC301 vs NC601 XL…". The body Article says `dateModified 2026-11-30` while BlogPosting says `2026-12-05T06:35` (both live). That is correct by the README rule (the box only repeats facts), but there are two different values on one page. Fix at each post's next rebuild:

  ```python
  from site_index import publisher_posts
  title = next((P["title"] for P in publisher_posts().values() if pathlib.Path(P["dir"]).name == d.name), cfg["list_name"])
  org = {"@type": "Organization", "@id": "https://acts39.blogspot.com/#org", "name": "Verdict Picks", "url": "https://acts39.blogspot.com/"}
  art = {"@context": "https://schema.org", "@type": "Article", "@id": url + "#article", "headline": title, "mainEntityOfPage": url,
         "author": {**author.PERSON, "@id": "https://acts39.blogspot.com/p/about-verdict-picks.html#prof-h"}, "publisher": org}
  ```

  This ties every post to the Organization and Person `@id`s that the About page now declares. 02-ai-search also recommends the headline change.

* **m2. Verdict box position and repetition.**
  * **Where it sits** (Playwright, live):

    | Viewport | Post type | Box starts at | Box height | Shown in first screen? |
    |---|---|---|---|---|
    | 390 px phone | no Short | y=1,771 to 1,862 px | 641 to 717 px | no (screen ends at 844) |
    | 390 px phone | Short on top (doorbell, robot) | y=2,426 to 2,462 px | 641 to 717 px | no |
    | 1366 px desktop | any | y=1,337 to 1,984 px | not measured | no (screen ends at 768) |
  * **LCP and cover:** the box does **not** push the cover down. The cover (`loading="eager"`, 1200×630) sits at y=303 px on a phone and stays above the box. The measured LCP element is the theme header block at y=0, which is unaffected.
  * **Repetition:** the box repeats the pick and its price, which the intro (330 to 400 words), Key takeaways and the top-pick box also state. On CREAMi, "$199.99 at Target, Best Buy and Walmart (list $229.99)" appears four times before the first H2, which is at y≈12,500 px on a phone.
  * **Search risk:** this is not a ranking risk. It is about 650 to 720 px of extra scrolling before the comparison.
  * **Fix:** drop the pick and price bullet from Key takeaways on the 8 posts (keep the other takeaways), or move the box up directly under the byline. Either way the box keeps its role as the single summary.

* **m3. Box button anchors.** All 8 anchors resolve, each exactly once (live). But "Jump to the comparison ↓" goes to `#traps` (KitchenAid, `verdict-boxes.json:60`), `#math` (humidifier, `:99`) and `#test` (SAD, `:20`), while `#compare` exists on the first two. Set the KitchenAid and humidifier anchors to `"compare"`. For SAD, add `"anchor_label": "Jump to the lab test ↓"`, and have `verdict_box.py` read `c.get("anchor_label", "Jump to the comparison ↓")`.

* **m4. Favorites link.**
  * **Coverage:** it is added only at publish time, so 40 of 48 live posts lack it (curl). It reaches the rest only as each post is republished, which is the right pace.
  * **Position:** it is the last element of the page, below the existing Follow block. Move it inside the Follow block built by `assemble_post.py` (next to RSS and YouTube), so there is one follow area and the repo's `post.html` matches what is live.
  * **Link:** wording, `target`/`rel`, and the deeplink `https://www.google.com/preferences/favorites?q=acts39.blogspot.com` (HTTP 200) are fine.

* **m5. Card links.**
  * `link_cards.py:171` gives the card thumbnail `alt=""`, so 315 image links carry no anchor text, and 315 text CTAs say "Read the guide".
  * The title link in each card is descriptive, so this is minor. Set `alt` to the guide's title (the link is `aria-hidden`, so screen readers are not affected).

* **m6. POSTS entry without a URL.** `publish_blogger.py:358` `black-friday-2026-best-sellers` has no `"url"`. Add `"url": "https://acts39.blogspot.com/2026/11/black-friday-2026-best-sellers.html"`. Until then a retitle would create a duplicate post.

* **m7. Theme items still pending.** Each was recommended in October.
  * The post title is an `<h3 class='post-title entry-title'>` and the blog name is the only `<h1>`.
  * No `twitter:card` and no `max-image-preview:large`.
  * `robots.txt` lists only `sitemap.xml`. `sitemap-pages.xml` exists, with 14 pages.

  Canonical (48/48 self-referencing, including on `?m=1`), `og:url`, `og:title` (equal to `<title>`) and `og:image` (1200×630 proxy of `cover.jpg`) are correct. No `noindex` was found.

* **m8. AI-video post.** `aivideo` (Claude + Higgsfield) is outside every cluster.
  * It has no inbound link from any post, and its More guides point to car posts.
  * Give it no new links. If Search Console shows no impressions by mid-January, move it to profhlab.com, or set Post settings → Custom robots tags → noindex (needs custom robots header tags enabled).

---

## Owner proposals A and B: verdict

### A. Hub and spoke

| Part | Verdict | Why (data) |
|---|---|---|
| Price Check link after every verdict box ("5-Minute Deal & Price Check Tool") | **Reject** | 48/48 posts already link `/p/price-check.html` (nav line plus the "Price check" section). The name is wrong: Price Check is a dated list page, and the "5-minute check" is the post `/2026/11/is-that-black-friday-deal-real-2026.html`. A third link right after the box's Amazon button adds nothing for search. If wanted, add one sentence in the existing "Price check: is today's price a good one?" section linking [our dated Price Check lines] and [the 5-minute fake "was" price check]. |
| Mid-post: Recall Check plus 2 same-cluster posts (the three triangles) | **Adopt the triangles; Recall Check only where there is a recall section** | The triangles are the right clusters, but today they are mostly More guides-only (see the plan, rows 1 to 4, 8 to 13 and 22 to 25). Recall Check is already linked from 48/48 posts; add a prose link only in `#recalls` sections. |
| Toon page link before the conclusion in every post | **Reject** | Off-topic, site-wide, repeated. The 3 posts with a Short already link "All episodes". |
| Shared footer box "Verify Before You Buy" | **Reject** | It duplicates the nav line ("Price Check · Recall Check") that every post already has, and is boilerplate. |
| Hubs link back to every post with "Read Full Safe Alternative Guide →" / "See Full Model Comparison →" | **Reject as worded** | A hub should link its topic, with the guide's title as the anchor (hub cards already do). Identical generic anchors on many links contradict proposal B. |
| No orphans; each new post gets 2 links from older related posts | **Adopt** | This is the gap M4 measures. Make it a publish-day step with `inbound_report()`. |

### B. Anchor text

| Rule | Verdict | Current state |
|---|---|---|
| Descriptive partial-match anchors with model numbers; vary exact match | **Adopt** | Prose anchors are already descriptive; the card CTAs are not (m5). |
| No "click here" | Already true | 0 found. |
| At most 2 links per paragraph | **Adopt for prose only** | Not a Google rule. 128 `<p>` blocks hold 4 or more links, mostly the nav line and source lines, which should stay. |
| Every Amazon link `rel="nofollow sponsored noopener"` | Already true | 663 of 663 Amazon links in the posts. |
| Never link a static price | Already the rule | README §0. |
| Button "Check Current Price on Amazon →" | **Optional** | Buttons say "See today's price on Amazon →" (52), "Check the price on Amazon" (196) and "See today's price" (336). For clarity, standardize on wording that names Amazon. That is a compliance and UX choice, not a ranking factor. |

---

## What is good and should stay

* **URLs:** they stayed unchanged through the retitle. The publisher finds a live post by URL first, so a title change cannot create a duplicate (`publish_blogger.py` step 3). `aliases` keep the old titles.
* **Head tags on all 48 posts:** self-referencing canonical, including on `?m=1`, `og:title` equal to `<title>`, and a crawlable `cover.jpg` as `og:image`. The cover is `loading="eager"` and sits above the verdict box.
* **About JSON-LD** parses as valid JSON on the live page:
  * Organization (`@id` `#org`, name, url, `logo`, which returns HTTP 200 image/png, and `sameAs` YouTube @profhlab);
  * Person (`@id` `#prof-h`, `jobTitle`, `sameAs` profhlab.com/about and @profhlab, `worksFor` → `#org`).

  It is the right shape for Google's Organization guidance. Only m1's `@id` links from the posts are missing.
* **Verdict box mechanics:**
  * it uses dated lines from non-Amazon stores;
  * its button is `rel="nofollow sponsored noopener"`, with the paid-link line now above it;
  * it never shows an Amazon price;
  * its anchors all resolve.
* **Sitemaps:** `sitemap.xml` has all 48 post URLs, each with a `lastmod` that moves only for posts actually republished. `sitemap-pages.xml` has all 14 pages.
* **No broken post links** inside the posts themselves; the only broken links are on the Best Sellers hub (B2).
* **Every Amazon link** in the posts carries `sponsored` and `nofollow`.
* **The answer-first intros** already put the pick, the number and the source in the first 100 words, which is what search snippets and AI answers extract.

Files: this report, `/home/user/claudefold/research/expert-review-2026-12/01-technical-seo.md`. The link-graph scripts and the live HTML I fetched are in the session scratchpad, `/tmp/claude-0/-home-user-claudefold/284e9694-0538-5804-ad9c-27e9ba9e903a/scratchpad/work/` and `.../scratchpad/seo01/`.
