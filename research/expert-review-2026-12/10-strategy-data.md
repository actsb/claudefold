# 10 — Content strategy and data review (expert review, 2026-12-05)

Reviewer role: content strategist and data analyst for affiliate publishers.
Scope: the new queue order (`daily/queue.json`, 35 queued, 20 of them new from `research/amazon-us-best-sellers-2026-12.md`), clusters and hubs, the five-format rule (`daily/README.md` §2), the measurement plan, the brand architecture, a 90-day plan, a re-ordered top 15, refresh priorities, and which proposals to drop.

Method: I read the repository files cited below and the live pages, fetched with curl on 2026-12-05 (`/p/recall-check.html`, `/p/robot-vacuums.html`, `/p/smart-glasses.html`, `/p/wireless-earbuds.html`, `/p/follow-verdict-picks.html`, the home page, the SAD-lamp post, `youtube.com/@ubuntu29`, `youtube.com/@profhlab` and `profhlab.com`). I ran 7 US web searches to check who ranks for the candidate topics. I opened no Amazon pages and edited no file except this report.

Data limits: there is no GA4, no Search Console read access and no Associates data in the repository. Every traffic statement below comes from `daily/traffic-log.md` (Blogger stats, which include our own visits), Blogger's live "Popular posts" widget, and the YouTube Analytics numbers in `research/youtube-caption-languages-2026-12.md`. Treat the rankings below as a ranking, not a forecast.

---

## Top findings

| # | Severity | Finding |
|---|---|---|
| 1 | **BLOCKER** | The live Robot Vacuums hub recommends a vacuum the guide says can no longer be bought. Its short answer is the Roborock Saros 10R, but the guide dropped it on Nov 24 because it is no longer sold new in the US. |
| 2 | **MAJOR** | All three of the most-read posts lead with a sale that ended Nov 30: smart glasses, robot vacuums and Pixel vs Galaxy. The improve rotation would not reach them for weeks. |
| 3 | **MAJOR** | 22–23 of the 48 posts are missing from the improve rotation. These are nearly every post published since about Oct 21, including the November tech posts and the car and recall posts, so the "oldest first" rule never selects them. |
| 4 | **MAJOR** | Every post's Follow button, and the Follow page, link YouTube `@ubuntu29`. That is a different channel ("UBunTu 노을", `UCqSAJV1MDv3l0lIebQbEL7Q`), not Prof H Lab (`UC_U8SBTCVsVrJc-yyBuv4-Q`). |
| 5 | **MAJOR** | About a third of the queue order does not fit demand, competition or commission. The main problems: crowded SERPs (coffee pods, Fire TV), 1% categories (laundry, store brands), a templated "best tools" list (cleaning reset), wrong-season topics (dehumidifier in January), duplicates of live guides (robot mop types, bidet attachment vs seat), and the best gaps left near the end (Shark NV352 vs NV356E, floor liners, espresso). |
| 6 | **MAJOR** | 10 queued titles say "2026" but are now scheduled for 2027, and nothing in the scaffolder updates the year. |
| 7 | **MAJOR** | Recall Check, the hub for our strongest format, does not link any of our three recall posts. |
| 8 | **MAJOR** | No measurement can attribute an Amazon click or order to a post, and the Associates 180-day deadline (estimated mid-February 2027) is about 10 weeks away. |
| 9 | **MAJOR** | Brand: "Verdict Picks" shares its name with verdictpicks.com, a same-niche Amazon deals site. Our own entity is split across acts39, Verdict Picks, Prof H Lab and ubuntu29. Recommendation: `picks.profhlab.com`, switched in early January. |
| 10 | **MINOR** | Five-format rule: keep it as the quality bar. Add a sixth, cheaper format ("fix it / upkeep / consumables"), because in practice the rule forces every queued post into a 3,000–7,000-word roundup. |

---

## 1. Findings in detail (with fixes)

### F1 BLOCKER — Robot Vacuums hub gives a wrong recommendation (live)
* **Evidence:**
  * `brand/pages/hub-robot-vacuums.html:35` and the live `/p/robot-vacuums.html` both read: "Short answer: the **Roborock Saros 10R** when it's under $1,000."
  * The guide's lead, `posts/2026-09-best-robot-vacuums/src/00-easy.html:7`, reads: "The Dreame X50 Ultra … Our old top pick, the Roborock Saros 10R, is no longer sold new in the US."
  * `daily/improve-log.md`, entry of 2026-11-24, records the same change.
* **Fix:** replace the sentence with: `Short answer: the <strong>Dreame X50 Ultra</strong> for most homes (the Roborock Saros 10R we used to pick is no longer sold new in the US, checked Nov 24, 2026).` Then publish `--page` for that hub only.
* **Same class, MAJOR:** `brand/pages/hub-smart-glasses.html:35` says "the Xreal One Pro for movies on a plane". The guide's lead (`posts/2026-09-best-smart-glasses/src/00-easy.html:7`, also live in the Popular-posts snippet) says "the **Viture Luma Pro** at $339". Change the hub to match the guide.
* **Rule to add to README §7:** "When a post's top pick changes, update the matching hub's 'Short answer' in the same run."

### F2 MAJOR — The three most-read posts are dated by an expired sale
* **Evidence:**
  * The live Blogger "Popular posts" widget (fetched 2026-12-05 from the SAD-lamp post) lists, in order: Best Smart Glasses, Best Robot Vacuums, and Pixel vs Galaxy Black Friday.
  * Their leads read: "$284 … through Cyber Monday, November 30, 2026" (glasses); "Which robot vacuum should you buy this Black Friday week? … through November 30" (vacuums). The Pixel post's title is "Pixel vs Galaxy Black Friday 2026" (`posts/2026-11-pixel-galaxy-black-friday-ai-subscription-bundles/post-meta.md`).
  * By the rotation in `daily/improve-log.md` (oldest "Last improved" first), the next picks are bissell (10-25), power-stations (10-27), pets and dogs. The popular posts were improved on 11-24 and 11-29, so they come up last.
* **Fix:**
  * Override the rotation for the next three improve days (Dec 8, 10 and 12): glasses (the Android XR glasses go on sale Dec 10, per the 11-29 log), robot vacuums, then Pixel.
  * Retitle the Pixel post to its evergreen question. Keep the URL and add the old title to `aliases`. Example: "Pixel vs Galaxy: Is the Included Google AI Pro Worth It? (2026–27)".
  * Add to README §2a: "An improve day first takes any post whose lead or verdict names a date that has passed, most-read first (Search Console clicks once available; until then, Blogger's Popular posts widget)."

### F3 MAJOR — 23 posts are outside the improve rotation
* **Evidence:** `daily/improve-log.md` has 25 table rows, but `posts/` has 48 folders. I matched the URLs in the `POSTS` list of `scripts/publish_blogger.py` against the table. At least 21 posts have no row:
  * Furhaven dog bed, Instant Pot models, meat thermometer, tire inflator, winter car kit, NOCO GB40 vs GB50
  * TVs, Alexa+ speakers, doorbells, Kindle, Pixel vs Galaxy
  * heated-blanket recalls, heating cost, hand-warmer recalls, humidifier, SAD lamp
  * BF vs CM, fake-deal check, robot vacuums without a camera, KitchenAid, Ninja Creami
* BF 2026 Best Sellers also has no row. That makes 22 or 23 of 48.
* **Fix:**
  * Add a row for every published post. Set "Last improved" to its publish date and mark "Seasonal = yes" for the deal and gift posts.
  * Add a check to `scripts/daily_post.py` (or the publish step) that appends the row when a queue entry becomes `published`.

### F4 MAJOR — Readers are sent to the wrong YouTube channel
* **Evidence:**
  * `scripts/assemble_post.py:368` has `"youtube": "https://www.youtube.com/@ubuntu29"`.
  * The same link appears at `brand/pages/follow.html:11` and `:29`; line 29 also says "Noeul the Jindo testing the dog gear".
  * The live SAD-lamp post's follow block links `@ubuntu29`.
  * `@ubuntu29` resolves to channel `UCqSAJV1MDv3l0lIebQbEL7Q`, titled "UBunTu 노을", with 12 subscribers. `@profhlab` resolves to `UC_U8SBTCVsVrJc-yyBuv4-Q`, titled "Prof H Lab", with 4 subscribers. That is the channel that carries the Toon Shorts and the one `scripts/publish_blogger.py` subscribes readers to.
* **Fix:**
  * Set `FOLLOW["youtube"] = "https://www.youtube.com/@profhlab"`.
  * Replace follow.html line 11 with: `<li><strong>YouTube:</strong> Verdict Picks Toon Shorts and season videos, at <a href="https://www.youtube.com/@profhlab" …>Prof H Lab (@profhlab)</a>.</li>`
  * Replace the sentence on line 29 with: `The Verdict Picks Toon Shorts (AI-drawn comics that sum up a guide's numbers) and the season videos are on <a href="https://www.youtube.com/@profhlab">Prof H Lab</a>.` This also removes the unsupported "testing" wording.
  * Republish the Follow page now. Let posts pick up the change on their next rebuild; never republish them all at once (README §2a).

### F5 MAJOR — Queue order versus demand, competition, commission and season
See section 2 for the full table and section 3 for the re-ordered top 15. The SERP evidence I checked on 2026-12-05:
* **Shark NV352 vs NV356E:** the top results are thin or spammy comparison sites, including another blogspot (comparezonehq.blogspot.com) and forum-profile spam, and they disagree on specs. This is the easiest win in the queue, and it sits at #25.
* **WeatherTech vs Husky vs TuxMat:** every result is written by a brand or reseller (weathertech.com, huskyliners.com, 3wliners.com, realtruck.com). There is no neutral page, Automotive pays 4.5%, and sets cost $100–300. It sits at #18, after the salt season has started.
* **Breville Barista Express problems:** results are Best Buy review pages, Which? (UK) and a shopsavvy answer, with no neutral US synthesis. Kitchen pays 4.5% on about $500–700, the highest commission per order in the queue. It sits at #23.
* **Nespresso vs Keurig cost per cup:** Tom's Guide, CNN Underscored, Reviewed, TechRadar and Food Network all cover it. It is crowded, and pods pay 1% (Grocery). It sits at #8; move it down.
* **Fire TV Stick 4K vs 4K Max (Vega OS):** AFTVnews, Tom's Guide, TechRadar, Android Central and Notebookcheck all cover it. It is crowded and newsy; move it down.
* **"Is my air fryer recalled":** results are CPSC plus syndicated local-TV stories about the Gourmia recall. None gives a consolidated model-number list, which is our recall-check format, the same as the hand-warmer post. Keep it and move it up for the Dec 25 unboxing.
* **Power bank airline rules:** crowded (Frommers, PIRG, Techlicious, airline pages). There is a fresh hook: Frommers reports lithium-battery rule changes in 2027. Keep it for holiday travel, and title it for 2027 so it lasts past January.

### F6 MAJOR — 2026 titles on posts that will be published in 2027
* **Evidence:** I mapped the queue order to Mon/Wed/Fri slots from Dec 7. These titles say 2026 but land in 2027:
  * cleaning-reset (`daily/queue.json:1922`, slot Jan 1; its hook still says "publish by Nov 20", `:1929`)
  * pillow-cost-per-year (`:2129`, Jan 18)
  * shower-filter-hard-water (`:2189`, Jan 22)
  * dehumidifier-that-lasts (`:2279`, Jan 29)
  * store-brand-vs-name-brand (`:2459`)
  * bidet-attachment-vs-seat (`:2490`)
  * robot-mop-types (`:2519`)
  * dog-gps-tracker-cost (`:2549`)
  * kettle-that-lasts (`:2579`)
  * shower-caulk-mold (`:2609`), all in February.
* `scripts/daily_post.py` never rewrites the year; its only year handling is the docstring and the pins header.
* **Fix:** in `daily_post.py new`, replace a 20XX year in `title`/`slug_title` with the year of the publish date, and print a warning. Also fix the 10 titles by hand now. The `date` fields of the 15 older entries are stale too (for example litter-box `2026-12-11` sits in the Dec 21 slot). Rewrite all queued dates to their real slots so the plan reads true.

### F7 MAJOR — Recall Check does not link the recall guides
* **Evidence:** the live `/p/recall-check.html` links six posts in its body (earbuds, tire inflator, both BF hubs, Thanksgiving, heating cost) and none of:
  * `/2026/11/heated-blanket-recalls-2026.html`
  * `/2026/11/rechargeable-hand-warmer-recalls-2026.html`
  * `/2026/10/dreo-space-heater-review-2026.html` (the DR-HSH015 recall)
* The Robot Vacuums hub also does not link `/2026/11/robot-vacuums-without-camera-2026.html`.
* **Fix:** add a "Our recall guides" card list (`<ul class="vp-linkcards">`) at the top of Recall Check, under the how-to-check paragraph. It should list the three posts now, and power banks, air fryers and walking pads as they publish. `scripts/recall_check.py` should render it from a list of keys, so the Saturday refresh keeps it current.

### F8 MAJOR — Clicks and orders cannot be tied to posts, with the 180-day deadline near
* **Evidence:**
  * The live pages carry no `G-` tag.
  * `daily/amazon-performance-2026-11-19.md` §2.3: "어느 글에서 아마존 클릭이 나오는지 모릅니다" (we do not know which post produces Amazon clicks).
  * The three-sale deadline is "2027년 2월 중순 마감 추정" (estimated mid-February 2027; same file, §2.1). The real sign-up date is still unconfirmed (`daily/chrome-tasks.md:63`).
  * Search Console data is not readable by sessions (`daily/search-console-bing.md` §5). The last indexed count on record is 4 pages (Oct 17, `daily/blogger-direction-2026-10-29.md` B3).
* **Fix:** the measurement plan in section 6. Week-1 owner actions take about 45 minutes in total.

### F9 MAJOR — Brand architecture
See section 7.

### F10 MINOR — Data hygiene
* `stocking-stuffers` (`daily/queue.json:602`) is `published` with the tire-inflator URL, and no post folder exists.
  * **Fix:** set `"status": "parked"`, delete `url`, and add `"parked": "2026-12-05: never written; URL was the tire inflator's"`.
* AdSense is linked and Auto ads are on. Blogger's page config reads `'adsenseClientId': 'ca-pub-2877545320607107' … 'adsenseHasAds': true, 'adsenseAutoAds': true` (live home and post HTML), but no `adsbygoogle` unit renders. Owner action: check the approval state in Blogger → Earnings. This settles the "is AdSense actually on the site?" question in OWNER-PROPOSALS D.
* `brand/pages/price-check.html` is 672,799 bytes. That is too heavy to put on every post's main path (see "Do not do", A1).

---

## 2. The 35 queued entries: verdict per entry

Scoring is my judgement from the evidence above.
* **D** = search demand in the next 10 weeks
* **W** = winnable by a small blogspot site
* **$** = commission per order (the rate × the typical ticket; rates from `daily/strategy-2026-10.md` §4.3 and Amazon's standard table, "verify" where the research says so)
* **S** = fit to the publish-date window
* **Dup** = overlap with a live post

Each is H/M/L.

| Queue # (now) | Key | D | W | $ | S | Dup | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | spot-cleaner-vs | M | M | M (3% × $90–250) | evergreen | Little Green review already names CleanSlate as the alternative | Top 15 → #16. Fine, but not first. |
| 2 | power-bank-recalls-flying | H | L–M | L–M | travel Dec 18–Jan 4 + 2027 rules | hand-warmer post covers FAA/TSA lightly | **Top 15.** Title it for 2027. |
| 3 | dog-food-price-per-pound | M | M | L (sends readers to Chewy/Costco) | evergreen | — | Later. Needs a monthly refresh we cannot staff yet. |
| 4 | winter-wiper-blades | H | L–M (CR, Bosch, AutoZone) | L (4.5% × $20–60, repeat) | Dec–Feb | — | **Top 15.** |
| 5 | car-battery-costco-walmart | H | M (Reddit-led) | L direct; M via NOCO jump starters | Dec–Feb | complements NOCO, winter kit | **Top 15.** |
| 6 | air-fryer-recalls-2026 | H | M | M–H (4.5% × $80–200) | unboxing Dec 25+ | — | **Top 15**, moved up. |
| 7 | litter-box-3-year-cost | M | M | M–H | evergreen | pet products post (light) | Later (#17). |
| 8 | coffee-pod-cost-per-cup | H | **L** (Tom's Guide, CNN, Reviewed, TechRadar) | L (pods 1%) | Dec 25 | — | Later. Re-scope to a narrower question or park. |
| 9 | enzyme-cleaner-vs | M | M | L | evergreen | — | Later; pair with spot-cleaner. |
| 10 | walking-pad-safety | H (Jan) | L–M | M (3% × $200–500) | Jan only | — | **Top 15.** Keep it inside Recall & Safety, not a new "fitness" hub. |
| 11 | adjustable-dumbbells-recall | M–H (Jan) | M (used-market recall question) | M | Jan only | — | **Top 15 (#15).** |
| 12 | cleaning-reset | M | **L** (head-term templated list) | L–M | Jan | links existing reviews | **Park.** Breaks README §2 ("not templated 'best X' lists"); stale hook. |
| 13 | super-bowl-antenna | H (late Jan–Feb 14) | L–M | L | must be live by about Jan 10 | TV post | **Top 15.** |
| 14 | label-maker-tape-cost | M | H (no source gives tape cost per foot) | L | Jan (GO Month) | — | Next after the top 15. |
| 15 | sunrise-alarm-subscription-cost | M | M–H ("is Hatch+ worth it") | M | Jan | SAD lamp post has 0 Hatch mentions, so no overlap | **Top 15.** |
| 16 | smart-ring-cost-per-year | H | M | H (4% × $300–500, verify) | Jan | — | **Top 15.** The one author-expertise fit besides robots. |
| 17 | thermal-curtains-vs-cellular-shades | H | M (data gap) | L | Jan heating peak | heating-cost post has 0 curtain mentions | **Top 15.** Builds the winter-comfort cluster. |
| 18 | floor-liners-vs | M–H | **H** (vendor-owned SERP) | **H** (4.5% × $100–300) | salt season now | — | **Top 15, #1.** |
| 19 | pillow-cost-per-year | M | M | L–M | Jan | Beckham review | Later; fix the year. |
| 20 | fire-tv-stick-models | H | **L** (AFTVnews, TechRadar, Tom's Guide, Android Central) | M (Amazon devices 4%) | Dec 25 | TV post mentions Fire TV twice | Later or park. Fold the Vega OS point into the TV post on an improve day. |
| 21 | shower-filter-hard-water | M | M (brand-run SERP) | L–M | evergreen | — | Later; fix the year. |
| 22 | fire-safe-ratings | M (tax season) | M | M | publish Jan 20–27 | — | Next after the top 15 (#18). |
| 23 | espresso-machine-what-fails | M–H (new owners after Dec 25) | **H** | **H** (4.5% × $500–700) | Dec 26–Jan | KitchenAid post (light) | **Top 15**, moved up. |
| 24 | dehumidifier-that-lasts | L in Jan (peak May–Aug) | M | M | **wrong season** | — | Move to April; fix the year. |
| 25 | shark-navigator-models | H | **H** (thin/spam SERP) | M (3% × $150–230) | evergreen | — | **Top 15, #3.** |
| 26 | cordless-vacuum-battery-life | H | M–H (consumable question) | M (batteries are bought online, so they convert) | gift sticks Dec 25+ | — | **Top 15**, moved up. |
| 27 | roomba-after-irobot-sale | M–H (Roomba 105 gift owners) | M | M–H | Dec 25+ | robot-vacuum guide has the Picea paragraph | **Top 15.** Scope it to app/support/parts plus the 2025–26 lineup; do not re-rank all robots. |
| 28 | laundry-detergent-cost-per-load | H | L (CR owns it) | **L (1%)** | evergreen | — | **Park.** |
| 29 | nonstick-pan-pfas-lifespan | M–H | L–M | M–H | evergreen | — | Later (February). |
| 30 | store-brand-vs-name-brand | H on Reddit | M | **L (1%; buyers go to Costco/Target)** | evergreen | — | **Park.** |
| 31 | bidet-attachment-vs-seat | M | M | M | evergreen | **best-bidet guide already covers electric seats (21 mentions)** | **Fold** into the bidet guide as an H2 on its next improve day. |
| 32 | robot-mop-types | M | M | M | evergreen | **robot-vacuum guide has "Roller mop vs. pads" (25 roller-mop mentions)** | **Fold** into the robot-vacuum guide. |
| 33 | dog-gps-tracker-cost | M | M | L–M (subscriptions earn nothing) | Feb | AirTag 2 review | Later. |
| 34 | kettle-that-lasts | M | M | L–M | evergreen | — | Later. |
| 35 | shower-caulk-mold | M | M–H (problem-solving) | L | evergreen | — | Later. It is the sixth-format pilot (section 5). |

New "fitness" cluster: do not open a Best Sellers section for two posts. File both under Recall & Safety (the research itself suggests this, §5 last line).

---

## 3. Re-ordered top 15 (keys, with reasons)

Slots are Mon/Wed/Fri from Dec 7. Assumptions:
* A new post on this site needs 1–3+ weeks to index (the last known count was 4 indexed pages, in October). So December posts should aim at late-December-to-February demand, not pre-Christmas gifting.
* Kitchen and car pay 4.5%. Tickets of $100–700 matter more than volume while traffic is tiny.
* With the 180-day Associates deadline near, posts with online buy intent come first.

| # | Slot | Key | Why here |
|---|---|---|---|
| 1 | Mon Dec 7 | `floor-liners-vs` | Salt season is now. The SERP is all brand and reseller pages (weathertech.com, huskyliners.com, 3wliners.com, realtruck.com), so a neutral comparison has a gap. Highest Automotive ticket ($100–300 × 4.5%). Seventh car post: it opens the car hub. |
| 2 | Wed Dec 9 | `power-bank-recalls-flying` | Holiday travel Dec 18–Jan 4. Its recall table feeds Recall Check. Retitle it "…2027" (Frommers reports 2027 rule changes) so the post does not date in three weeks. Link it from the hand-warmer recall post, which already covers FAA/TSA. |
| 3 | Fri Dec 11 | `shark-navigator-models` | The weakest SERP in the queue (spam and blogspot pages disagree on cord, path and warranty). Both models were NBC reader best-sellers in both 2026 Prime events. Evergreen buy intent; floor-care cluster, which is our #2 most-read hub. |
| 4 | Mon Dec 14 | `air-fryer-recalls-2026` | Gourmia GTF7530 recall (Nov 5) plus Christmas unboxing. No consolidated US model-number list ranks; the results are CPSC and syndicated local-TV stories. Kitchen 4.5%. Opens the kitchen hub. |
| 5 | Wed Dec 16 | `espresso-machine-what-fails` | New owners from Dec 25 search for grinder, gasket and descaling problems. The SERP is Best Buy review pages and Which? (UK). Highest commission per order (about $22–32). |
| 6 | Fri Dec 18 | `car-battery-costco-walmart` | Cold-snap battery failures. r/Frugal threads with 436–845 comments (the entry's hook). The money is in the jump-starter and tester links (NOCO GB40/GB50, 4.5%), not the batteries. |
| 7 | Mon Dec 21 | `cordless-vacuum-battery-life` | Dyson V8/V10 and Levoit sticks were 2026 best-sellers and gifts. Replacement batteries are an online purchase, so this is the consumable that converts. Floor-care cluster. |
| 8 | Wed Dec 23 | `roomba-after-irobot-sale` | Roomba 105 was a Cyber Monday reader best-seller (NBC, Nov 30), so recipients will ask from Dec 25 whether the app and parts will keep working. Prof. H's robotics expertise applies, the only cluster where it fully does. |
| 9 | Fri Dec 25 | `winter-wiper-blades` | Peak Dec–Feb, a repeat purchase twice a year, and car-cluster depth. Low ticket, so not earlier. |
| 10 | Mon Dec 28 | `walking-pad-safety` | January peak. The CPSC Sperax stop-use warning and weight-limit math are a gap that fitness publishers skip. Already titled 2027. |
| 11 | Wed Dec 30 | `thermal-curtains-vs-cellular-shades` | January is the heating peak. The DOE per-window math joins the winter-comfort triangle (heating cost ↔ humidifier ↔ SAD lamp), our freshest cluster. |
| 12 | Fri Jan 1 | `super-bowl-antenna` | Must be live by about Jan 10 for Feb 14 (research §4.1). The FCC-map tutorial is the evergreen half. |
| 13 | Mon Jan 4 | `sunrise-alarm-subscription-cost` | January sleep resolutions. "Is Hatch+ worth it" is a narrow, winnable question. It gives the SAD-lamp post its first inbound link (it has 0, section 4). |
| 14 | Wed Jan 6 | `smart-ring-cost-per-year` | Oura Ring 5 was on Adobe's Cyber Monday list, so January owners and buyers will search. High ticket. Subscription-cost theme, the same one that serves our doorbell and Alexa+ posts. |
| 15 | Fri Jan 8 | `adjustable-dumbbells-recall` | The January-only window closes after this. The question of whether a used BowFlex 552 is recalled persists. |

**Next five:**
16. `spot-cleaner-vs`
17. `litter-box-3-year-cost`
18. `fire-safe-ratings` (keep near Jan 25)
19. `label-maker-tape-cost`
20. `nonstick-pan-pfas-lifespan`

**Park:** `cleaning-reset`, `laundry-detergent-cost-per-load`, `store-brand-vs-name-brand`.

**Fold into live guides:** `bidet-attachment-vs-seat` into the bidet guide; `robot-mop-types` into the robot-vacuum guide.

**Move to April:** `dehumidifier-that-lasts`.

**Re-scope or park:** `coffee-pod-cost-per-cup`, `fire-tv-stick-models`.

**Mix check of the top 15:**
* Clusters: car 4, kitchen 2, floor care 3, recall/safety 3 (counting power bank, air fryer and walking pad, which overlap the others), comfort 2, tech/subscriptions 3.
* 7 of the 15 pay 4.5% or have a ticket over $300.
* No 1% category.

---

## 4. Clusters and hubs: research §5 and OWNER-PROPOSALS A versus what exists

**What exists:**
* Best Sellers: 45 post links.
* Four single-guide topic hubs (power stations, robot vacuums, smart glasses, earbuds). Each is about 450 words of text and links its one guide plus a "More guides" set that is mostly off-topic. The live Smart Glasses hub links the tire inflator, dog bed, Instant Pot, NOCO GB40 vs GB50, thermometer and winter car kit.
* Price Check and Recall Check.

**In-body inbound links**, counted from every post's `src/00-easy.html` (excluding the injected "More guides" block):
* 0 links: meat thermometer, Ninja Creami, SAD lamp, AI video.
* 1 link: KitchenAid, Kindle, Pixel, hand-warmer recalls, humidifier, Owala and others.
* The most-linked post (16 links) is the **expired** Black Friday Home & Kitchen post, so link equity is pooling in a dead page.

**Verdict on the proposed hubs:**

| Proposal | Do? | Spec |
|---|---|---|
| Kitchen hub (`/p/kitchen.html`) | **Yes, by Dec 14** (with the air fryer post) | 8 live kitchen posts at 4.5% (Instant Pot ×2, KitchenAid, Creami, thermometer, Rubbermaid, Owala, Thanksgiving) plus air fryer, espresso and nonstick. Give it a real intro: a "running cost and what fails first" table across the cluster, not just links. Gives the 0-link thermometer and Creami posts inbound links. |
| Winter car hub (`/p/car.html`) | **Yes, by Dec 7** (with floor liners) | NOCO GB40, GB40 vs GB50, tire inflator, dash cam, winter car kit, car-lover gifts, plus floor liners, battery and wipers. |
| Recall Check as the safety hub | **Yes** | F7 fix: a "recall guides" card list at the top. Do **not** make it link every post (Proposal A); a hub links its topic. |
| Robot Vacuums → "Robot vacuums & floor care" | **Yes**, keep the URL `/p/robot-vacuums.html` | Add the no-camera post, Little Green, O-Cedar, Shark, cordless battery and Roomba posts; fix F1. |
| "Gadget true cost" hub | **Later (February)** | Earbuds, glasses, AirTag, Kindle, speakers, doorbells, TVs, Pixel, smart ring and Hatch belong together as "subscriptions and privacy". Build it once the smart ring and Hatch posts exist. Then point the three single-guide tech hubs' "More guides" at same-cluster posts. |
| Fitness section | **No** | Two posts do not make a cluster. |
| Toon page as an in-body hub on every post (A) | **No** | Entertainment, not topical; see "Do not do". |

**Page budget:** Blogger caps static pages at 20 (Blogger Help; verify in the dashboard). `sitemap-pages.xml` already lists 14 (`research/search-ai-visibility-2026-12.md` §1). Kitchen and car make 16, and the readership plan adds fake-deal checklist, cost-per-year, what's-new and buy-or-wait, which makes 20. Decide now which pages are worth a slot. My order: car, kitchen, cost-per-year calculator, fake-deal checklist. Fold "what's new" into the Follow page.

**Triangles from Proposal A:** keep all three; they are the right clusters.
* humidifier ↔ heating cost ↔ SAD lamp
* no-camera robots ↔ doorbells without a subscription ↔ Alexa+ speakers (as a privacy cluster)
* NOCO ↔ tire inflator ↔ winter car kit

Add the links only on improve days, two or three contextual anchors per post, so `lastmod` moves only with real edits (README §2a).

---

## 5. Is the five-format rule limiting growth?

**Short answer:** the five formats are not the problem. What limits growth is how the rule is applied.
* All 35 queued entries are `"format": "roundup"` (3,000–7,000 words, README §11).
* The live posts have a median of about 5,300 English words. That is my count of Latin-script words in each `posts/*/post.html` with script, style and SVG stripped; the largest is 17,230 (power stations).
* Every post also carries a Short, a comic, a verdict box, Price Check cards, a Korean summary and 10 FAQs.

So the site can only make three pages a week. The rule also has no slot for the cheapest high-intent pages, which are fixes, upkeep and refills.

**Evidence:**
* Research §0.1: the repeat-buy core is consumables.
* The Blogger benchmark (`daily/blogger-direction-2026-10-29.md` §2): successful Blogger shopping sites run 300–1,100-word posts and weekly series.
* The Popular-posts widget shows the long hubs drawing readers. Depth is fine for money pages; it is the wrong tool for narrow questions.

**Change (add to README §2):**
* **Format 6: "Fix it, upkeep and refills"** (900–1,500 words; one comparison table or one computed number; no comic required; Short optional). Examples tied to our money pages:
  * "Levoit Core 300 filter: genuine vs third-party, cost per year"
  * "How to descale a Keurig/Nespresso"
  * "Dyson V8 battery: genuine vs third-party"
  * "NOCO GB40 won't charge: what to check"
  * `shower-caulk-mold`, which already fits.
  * Each links up to its money page and earns from consumables.
* Cadence: Mon and Wed stay deep (formats 1–5); Friday may be format 6. That is still 3 posts a week, at about 40% less production time per week, which goes to refreshes and hubs.
* Raise to 4 posts a week only when Search Console shows at least 70% of posts indexed (section 6, target K3).
* Keep the bans in §2 (head terms, templated "best X", posts whose value ends on a sale date). The queue should obey them too; `cleaning-reset` does not.

---

## 6. Measurement plan

### Week 1 (owner, about 45 minutes in total)

1. **GA4**, 10 minutes:
   * Create a property and paste the `G-` ID in Blogger → Settings → Google Analytics Measurement ID (also in `research/readership-growth-2026-12.md` §7 #2).
   * In GA4: keep Enhanced measurement → Outbound clicks on.
   * Add an internal-traffic rule for the owner's IP.
   * Mark two key events, created in Admin → Events → Create event:
     * `amazon_click` = `click` where `link_domain` contains `amazon.com`
     * `store_click` = `click` where `link_domain` matches the other stores in `brand/stores.json`
   * Register `link_domain` and `link_url` as custom dimensions.
   * Link GA4 to Search Console.
2. **Search Console for sessions**, 15 minutes:
   * Re-issue the refresh token with `https://www.googleapis.com/auth/webmasters.readonly`. Readonly is enough for Search Analytics and the URL Inspection API; it is better than the full `webmasters` scope suggested in `daily/search-console-bing.md` §5.
   * In Search Console: confirm "Search generative AI features: included", and read the Pages report "Indexed" count into `daily/traffic-log.md` today. That number decides K3.
3. **Associates Central**, 10 minutes: read the sign-up date, and so the real 180-day deadline. Read clicks, ordered items and earnings since sign-up. Write them into `daily/traffic-log.md`.
4. **AdSense**: read the approval state in Blogger → Earnings (F10).

### Weekly, Saturday refresh (session, about 10 minutes, after the owner grants the scope)

* A new `scripts/gsc_report.py`, read-only, writes one row per week to `daily/traffic-log.md`:
  * clicks, impressions and average position (28 days, site and top 15 pages)
  * indexed / submitted, from the URL Inspection API on all post URLs (48 of 2,000 calls a day)
  * GA4 users, `amazon_click`, `store_click` and sessions by source (google, pinterest, youtube, kit, bing) — this needs the GA4 Data API with `analytics.readonly` on the same token, or an owner CSV
  * Associates clicks and orders (owner pastes)
  * Kit confirmed subscribers
  * YouTube: views, US share, average view duration and subscribers gained (YouTube Analytics API, now enabled per `research/youtube-caption-languages-2026-12.md`)
* **Decision rules** the routine applies:
  1. A page with at least 300 impressions in 28 days at average position 8–25 gets the next improve day (the "striking distance" rule). This replaces "oldest first" once data exists.
  2. A post with 0 impressions 6 weeks after publishing gets 2 inbound links and a title check.
  3. Each month, the cluster with the most `amazon_click` per 100 users gets one extra queue slot, and the worst cluster loses one.
  4. **YouTube gate (day 45, Jan 19):** if sessions from youtube.com are under 30 a month, *and* the US share of views is under 15% (it is 69 of 1,183 today, about 6%), cut Shorts to new-guide days only, stop making comics for improve days, and drop the five-day long-form to monthly. Average views of 7–25 seconds on about 50-second Shorts (the same file) point the same way. Today the owner-mandated daily Short costs a run's time for viewers who mostly cannot buy through Amazon.com links.
* **Optional:** two or three extra Associates tracking IDs (for example `vp-car-20`, `vp-kitchen-20`), used only on new or improved posts. That shows which cluster produces orders, not just clicks. It needs `check_post.py` to accept the new tags.

---

## 7. Brand architecture

**Today, four names point at one operation:**
* acts39.blogspot.com, titled "Verdict Picks"
* the author "Prof. H"
* YouTube "Prof H Lab" (@profhlab, 4 subscribers), plus a wrong link to "@ubuntu29" (F4)
* profhlab.com, a WordPress site titled "AI Tools, Tested — Not Hyped – Prof H Lab", read 2026-12-05

Blogger's own JSON-LD also says author "Ubuntu" and publisher "Blogger" (`research/search-ai-visibility-2026-12.md` §1).

verdictpicks.com is registered to someone else and runs "VerdictPicks – Best Amazon Deals Today", an Amazon deals site in our niche (`daily/strategy-2026-10-29.md` §4). Search and AI engines will tie the bare name "Verdict Picks" to the .com.

**Recommendation:**
1. **Domain: `picks.profhlab.com`** (a CNAME on the existing profhlab.com DNS; Blogger supports custom subdomains for free).
   * It unifies the entity with the author and the YouTube channel. Google Favorites accept subdomain-level sites (`research/search-ai-visibility-2026-12.md` §2).
   * It avoids a `.net` that sits next to a same-niche `.com`.
   * Blogger 301-redirects blogspot URLs, so pins and old links keep working.
   * **Do not** buy verdictpicks.net / getverdictpicks.com.
2. **Name:** keep "Verdict Picks" as the series and product name ("Verdict Picks by Prof H Lab" in the blog title, `og:site_name` and the Organization `name`, with `parentOrganization` Prof H Lab). The Toon stays "Verdict Picks Toon".
3. **Conflict to resolve first:** profhlab.com's tagline says "Tested". Verdict Picks' rule is "we compare published tests; never 'tested'" (README §0, §2). Before the two sites share a domain, change the parent's tagline or make sure no Verdict Picks page inherits it.
4. **When:** decide by Dec 15 and switch in the week of Jan 4–8, 2027.
   * The cost of moving grows with every pin, Favorite, subscriber and backlink. Search traffic is near zero now, so the switch is cheapest now.
   * Wait until after the Dec 18–Jan 1 holiday window, and not during an AdSense review.
5. **Order of steps:**
   1. Add the new URL to the Associates "Website and Mobile App List" before switching.
   2. Map the domain in Blogger and turn on the blogspot redirect.
   3. Add a Search Console property for `picks.profhlab.com`, then Change of Address (both properties verified).
   4. Update the YouTube descriptions' first-line URL and the Shorts band ("Full review & today's price: picks.profhlab.com", in `scripts/toon_shorts.py`) for new uploads only.
   5. Update the Kit form, the Pinterest profile and Bing.
6. **Do not** migrate to WordPress now (`daily/blogger-direction-2026-10-29.md` §3 keeps that decision for mid-February or 1,000 sessions a month; I agree).

---

## 8. Which existing posts to refresh first (in this order)

| # | When | Post / page | Why |
|---|---|---|---|
| 1 | Today (page only) | Robot Vacuums hub, Smart Glasses hub | F1: a wrong live recommendation. |
| 2 | Dec 6 (Sun) | Recall Check + Follow page | F7 and F4: the links are wrong or missing. Two page publishes, no post republish. |
| 3 | Dec 8 | Best Smart Glasses (most read) | The lead is dated "through Cyber Monday"; Android XR glasses go on sale Dec 10. Re-lead for post-holiday buyers and returns (return windows to Jan 31, research §2). |
| 4 | Dec 10 | Best Robot Vacuums (#2) | "This Black Friday week" lead. Link the no-camera post and the coming Shark/Roomba posts; prepare it as the floor-care hub's anchor. |
| 5 | Dec 12 | Pixel vs Galaxy (#3) | Retitle to the evergreen question (keep the URL and alias), remove the BF framing. |
| 6 | Dec 13 (Sat refresh) | Price Check entries of #3–5 | Their prices are dated Nov 25–29. |
| 7 | Dec 15 | Black Friday Home & Kitchen (16 inbound links) | Turn it into an evergreen "When to buy home and kitchen appliances: 2026 results and the 2027 calendar". Keep the URL and alias; keep the 2026 price outcomes as data. This recovers the link equity pooled in a dead page. |
| 8 | Dec 17 | Winter car kit, then NOCO GB40 (Dec 19) | Peak season. 4.5%. Car hub anchors. The car kit is not in the rotation at all (F3). |
| 9 | Dec 20 | Best Wireless Earbuds | Its BF/CM buy-now table (Nov 26) has expired. |
| 10 | Dec 22–27 | Heated blanket recalls, heating cost, humidifier | January peak. Add the comfort triangle links. Fills the 0–1-link gaps. |
| 11 | Jan | Meat thermometer, Ninja Creami, KitchenAid | 0–1 inbound links in a 4.5% cluster. Link them from the kitchen hub and the air fryer and espresso posts. |
| Skip | — | Thanksgiving, Prime Big Deal Days 2026, BF tech/car, BF best sellers, BF vs CM | Seasonal. Add a one-line "Covered 2026; next update before <event> 2027" note only when a post is rebuilt for another reason. |
| Gifts | Dec 7 only, light | Gifts under $50, car-lover gifts | Remove expired BF prices and add order-by dates. They are worth something only until Dec 24. |

---

## 9. The 90-day plan (Dec 7, 2026 → Mar 6, 2027) with numeric targets

The baselines are weak: Blogger views include our own checks, and GA4 and Search Console baselines come in week 1. Where a baseline arrives far from my assumption, keep the ratios and reset the absolute numbers on Dec 14.

### Targets

| # | Metric (source) | Baseline | Day 30 (Jan 5) | Day 60 (Feb 4) | Day 90 (Mar 6) |
|---|---|---|---|---|---|
| K1 | Qualifying Amazon sales (Associates) | unknown | ≥ 1 | **≥ 3 before the 180-day date** | ≥ 10 cumulative (toward the Creators API, 10 in 30 days) |
| K2 | `amazon_click` per week (GA4) | none | baseline | 40 | 80 |
| K3 | Posts indexed / published (Search Console) | 4 (Oct 17) | ≥ 50% | ≥ 70% | ≥ 80% |
| K4 | Google organic clicks, 28 days (Search Console) | unknown | 100 | 300 | 600 (stretch 1,000) |
| K5 | Google impressions, 28 days | unknown | 5,000 | 12,000 | 25,000 |
| K6 | GA4 users per week | about 150 (assumed: half of 350 Blogger views) | 250 | 400 | 600 |
| K7 | New posts published | 48 live | +12 | +24 | +36 (≤ 24 roundups; ≥ 12 in kitchen or car; 0 in 1% categories) |
| K8 | Improve days on posts | 25 in rotation | rotation covers 48 | 20 improved | 35 improved, every money page at least once |
| K9 | Hubs | 4 single + 3 tool | car, kitchen, Recall guides list, floor care | — | gadget true-cost hub |
| K10 | Kit confirmed subscribers (Kit) | 0 | 25 | 75 | 150 (from `readership-growth-2026-12.md`) |
| K11 | Sessions from youtube.com / month (GA4) | unknown | baseline | ≥ 30, else the YouTube gate (§6) | ≥ 60 |
| K12 | Pinterest sessions / month (GA4) | unknown | baseline | +50% | +100% |
| K13 | Live pages with a wrong or expired lead (scan) | ≥ 6 | 0 among the top 10 | 0 among money pages | 0 |

### Phases

**Dec 7–20: fix, measure, build the winter money pages**
* F1, F4 and F7 page fixes; complete the improve rotation (F3); queue years and dates (F6); park, fold and move the entries listed in §3.
* Owner: GA4, the Search Console scope, Associates sign-up date, AdSense state, and the domain decision by Dec 15.
* Posts #1–6 of §3. Car hub with #1, kitchen hub with #4.
* Refresh the three most-read posts and BF Home & Kitchen.

**Dec 21–Jan 17: unboxing, returns, resolutions**
* Posts #7–15 plus #16–17.
* Domain switch Jan 4–8.
* First `gsc_report.py` rows.
* Floor-care hub widened by Jan 10.
* Format-6 pilot: two posts (Levoit filter cost, NOCO won't charge).
* The YouTube gate is read on Jan 19.

**Jan 18–Mar 6: tax season, Super Bowl, data-driven queue**
* Fire safes, label maker, nonstick, litter box, spot cleaner and enzyme cleaner.
* From February, choose about half of each fortnight's posts by Search Console striking-distance queries and cluster `amazon_click` (§6 rules 1–3).
* Gadget true-cost hub.
* Run the queue refill (README §8) on Jan 18 with the evidence from GA4 and Search Console, not only best-seller lists.
* Mid-February: the Associates deadline review. If K1 is still under 3, re-apply with the same site later (`daily/strategy-2026-10.md` §4.1); keep every rule.

---

## 10. Proposals NOT to do (and why)

| Proposal | Source | Why not |
|---|---|---|
| A1. A Price Check link after every verdict box ("run the model number through our 5-Minute Deal & Price Check Tool") | OWNER-PROPOSALS A | It is not a tool: it is a 672,799-byte list page. Putting it right before the buy button pulls readers off the money path on the first screen. The post already has its own Price Check cards above the buy box (README §4). Link it once, in context, in the price section. |
| A2. A Toon page link "before the conclusion" in every post | A | An off-topic, site-wide repeated link with no search value. The Short already opens every post (README §4). |
| A3. A site-wide "Verify Before You Buy" footer box with three hub links, and hubs that "link back to every post" | A | Boilerplate. The nav line and More guides block already exist. A hub that links everything is not a topical hub. Link by cluster (§4). |
| D1. About tagline "Tested by Data" | D | Reads as a test claim. It breaks the "never 'tested'" rule and Google's deceptive-authorship guidance (`research/search-ai-visibility-2026-12.md` §2). |
| D2. How We Rank example "$39.99 doorbell + $4.99/month = $219.63" and price lines "across Amazon, Target, Walmart, Best Buy" | D | Not our data (our doorbell post uses Ring plus the cheapest plan at $189.96, per OWNER-PROPOSALS D), and Amazon prices are forbidden (README §0). |
| D3. "Thousands of verified owner reports", "NFPA cross-check" | D | Use only counts and sources that our posts actually contain. |
| Queue: `cleaning-reset`, `laundry-detergent-cost-per-load`, `store-brand-vs-name-brand` | research §4 / older queue | A templated head-term list; 1% categories where the buyer goes to Costco or Target. |
| Queue: `robot-mop-types`, `bidet-attachment-vs-seat` as new posts | older queue | They duplicate sections of live guides. Fold them in instead of creating a page that competes with our own guide. |
| Queue: `dehumidifier-that-lasts` in January | older queue | Wrong season. Move to April. |
| A "fitness" Best Sellers section | research §4 | Two posts; keep them under Recall & Safety. |
| verdictpicks.net / getverdictpicks.com | `daily/blogger-direction-2026-10-29.md` D1 | Confusion with the same-niche verdictpicks.com. Use `picks.profhlab.com`. |
| Migrating to WordPress now | — | No ranking gain; the publisher pipeline works. Revisit mid-February. |
| Raising to 4 or more posts a week now | — | Not until at least 70% of posts are indexed (K3). |

---

## 11. What is good and should stay

* **The five formats as the quality bar**, and the bans on head terms, templated lists and sale-date posts (README §2). The queue's research hooks are dated and sourced, and none cites Amazon prices, ratings or ranks (I checked all 35 `hook` fields).
* **Recall Check plus the Saturday refresh.** It is the series big publishers leave open, and the hand-warmer and heated-blanket posts show the format.
* **Running-cost and model-number titles.** The humidifier ($26–130 a month) and SAD-lamp (7 of 24) titles are the kind of computed number AI answers cite.
* **The seasonal thinking in research §2:** returns to Jan 31, resolutions, tax season, and Super Bowl on ABC. It has the right dates; only some slots needed moving.
* **Non-Amazon store rows, dated prices, and the "never republish all posts" rule.** Keep the `lastmod` discipline.
* **The readership plan's measures:** returning users, Kit confirmations and click rate, not views.
* **Prof. H's expertise limited to robots, smart home and AI gadgets** (README §0). This is why the Roomba and smart-ring posts rank high in §3, and why the domain should tie the blog to Prof H Lab.

---

### Sources (read 2026-12-05)

**Repository:**
* `daily/queue.json`, `daily/README.md` (§0, §2, §2a, §4, §8, §11), `daily/improve-log.md`, `daily/traffic-log.md`
* `daily/amazon-performance-2026-11-19.md`, `daily/strategy-2026-10.md` §4.3, `daily/strategy-2026-10-29.md` §4–5, `daily/blogger-direction-2026-10-29.md`, `daily/search-console-bing.md`
* `research/amazon-us-best-sellers-2026-12.md`, `research/search-ai-visibility-2026-12.md`, `research/readership-growth-2026-12.md`, `research/youtube-caption-languages-2026-12.md`
* `brand/pages/hub-*.html`, `brand/pages/follow.html`, `scripts/assemble_post.py:368`, `scripts/daily_post.py`, and `posts/*/src/00-easy.html`

**Live pages:**
* https://acts39.blogspot.com/p/robot-vacuums.html, /p/smart-glasses.html, /p/wireless-earbuds.html, /p/recall-check.html, /p/follow-verdict-picks.html
* https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html (Popular posts widget, follow block, AdSense config)
* https://www.youtube.com/@ubuntu29, https://www.youtube.com/@profhlab, https://profhlab.com

**SERP checks (US web search):**
* "Shark Navigator NV352 vs NV356E difference"
* "WeatherTech vs Husky Liners vs TuxMat winter comparison"
* "Breville Barista Express what fails first problems after 2 years"
* "Nespresso Vertuo vs Keurig cost per cup 2026"
* "Fire TV Stick 4K vs 4K Max Vega OS 2026"
* "is my air fryer recalled 2026 list"
* "power bank airline rules 2026 Southwest Delta United limits"

**Sources from those results:**
* comparezonehq.blogspot.com/2023/09/shark-nv352-vs-nv356e.html
* weathertech.com/research/comparisons/weathertech-vs-the-competition.html, huskyliners.com/blog/weathertech-vs-husky-liners-floor-mats/, 3wliners.com/blogs/car-mats/3w-vs-weathertech-vs-tuxmat-vs-husky-liners-the-2026-floor-mat-showdown
* bestbuy.com/site/reviews/…/6291169, which.co.uk/reviews/coffee-machines/…
* tomsguide.com/home/home-appliances/nespresso-vs-keurig-which-coffee-machine-will-save-you-the-most-money, amp.cnn.com/cnn/cnn-underscored/reviews/nespresso-vs-keurig
* aftvnews.com/amazon-announces-new-3rd-gen-fire-tv-stick-4k-running-vega-os-with-an-all-new-remote/, tomsguide.com/entertainment/streaming-devices/amazon-fire-tv-devices-explained-…
* cpsc.gov/Recalls/2027/Gourmia-Recalls-9-Slice-Digital-Air-Fryer-Ovens-Due-to-Burn-Hazard, kptv.com/2026/11/05/nearly-200000-air-fryers-sold-target-recalled-following-dozens-burns/
* frommers.com/tips/airfare/airline-rules-for-lithium-batteries-are-changing-in-2027-be-prepared/, digitalcitizen.life/thanksgiving-2026-flying-with-power-banks-tsa-southwest-delta-jetblue-rules-100wh/, support.southwest.com/helpcenter/s/article/Lithium-batteries
