# 02 · AI search / GEO review: would an answer engine cite these pages?

Reviewer lens: Google AI Overviews and AI Mode, ChatGPT search, Perplexity, Copilot. Date: 2026-12-05.

**Scope.** Four live posts (URLs from `daily/queue.json`):
* CREAMi (`daily/queue.json:1158`): https://acts39.blogspot.com/2026/11/ninja-creami-vs-deluxe-vs-swirl-2026.html
* Doorbell (`:861`): https://acts39.blogspot.com/2026/11/video-doorbells-without-subscription.html
* Humidifier (`:1193`): https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html
* SAD lamp (`:1228`): https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html

I also checked the Favorites claim in `research/search-ai-visibility-2026-12.md` against Google's own pages.

**Method.**
* Pages fetched with curl at about 11:38 UTC on 2026-12-05. All four return 200 to the OAI-SearchBot, PerplexityBot, bingbot and ChatGPT-User user agents. `robots.txt` blocks only `/search` and `/share-widget`.
* Each page was parsed for: the H2s and the first `<p>` under each, the JSON-LD blocks, the tables, the visible dates and the sitemap `lastmod`.
* The Favorites tool was rendered in Playwright.
* No files were edited except this report. Nothing was published or committed.

Terms used below:
* **Answer-first rule:** `daily/README.md:120`. Under every question H2, the first paragraph is a standalone 40–60-word answer with a number, its source and its date, and no links.
* **Question H2:** an H2 that ends in "?".

---

## 0. Verification: Google "Favorites" and the deeplink

| Claim (research file) | Verdict | Evidence |
|---|---|---|
| Favorites launched 2026-12-01 (`research/search-ai-visibility-2026-12.md:56`) | **Correct.** The rollout was still finishing on Dec 2. | Google's own post, dated 2026-12-01: "Today, we're rolling out new audience loyalty features… combining Preferred Sources in Search and Follows in Discover into one simple feature — Favorites" (https://blog.google/products-and-platforms/products/search/discovery-updates-insights/). Search Engine Roundtable (Dec 1, 2026, 8:30 ET) quotes Rajan Patel of Google on Dec 2: "We're still in the process of rolling this out fully." Google's docs page does **not** state a launch date; it shows "Last updated 2026-12-04 UTC". |
| Deeplink format `https://www.google.com/preferences/favorites?q=<site>` | **Correct.** | Docs: "Use the following URL format… `https://www.google.com/preferences/favorites?q=Your_Website's_URL`". Google's example is `?q=example.com` (no scheme), so `?q=acts39.blogspot.com` matches (https://developers.google.com/search/docs/appearance/favorites). |
| A blogspot subdomain is eligible | **Correct in principle.** | Docs: "Only domain-level and subdomain-level sites are eligible… `https://code.example.com/` [is] eligible". |
| The deeplink works for our site | **Not verifiable from here.** | The link sends a signed-out browser to `accounts.google.com/v3/signin/…` (Playwright, 12-05). The docs make the promotion methods conditional: "If your site appears in the favorites tool (to check, enter your site in the tool's search box)". The owner's 1-minute signed-in check in research action 6 is still required. |
| The AI Mode / AI Overviews badge needs AI inclusion in Search Console | **Correct.** | Docs: "you must make sure your site is included in Search generative AI features in Search Console". |
| Live implementation | **OK.** | All four posts end with `<p id="vp-favorites">…Add Verdict Picks to your Google favorites</a>` (`scripts/publish_blogger.py:477-486`). The live Follow page carries it too. The wording says "favorites", with no "Preferred Sources" text and no G logo, which matches Google's instruction to custom implementations. |

The same Google post contains two facts that make other lines of the research file out of date (see m8).

---

## 1. Findings

### BLOCKER

**B1. The doorbell post's new title and verdict box present an expired sale price as the current 3-year cost of a Ring.**
* **The claim.** The title set today reads "…No-Fee Doorbells vs Ring's $189.96 3-Year Cost" (`scripts/publish_blogger.py:302`, `daily/queue.json:847`). The verdict box repeats it: "Ring with the cheapest plan: $189.96" (`brand/verdict-boxes.json:13`). That figure is $39.99 + 3 × $49.99, using the Nov 11 sale price of the Ring Battery Doorbell 2K.
* **The price today.** ring.com's own Product JSON-LD on 2026-12-05 shows `"name":"Battery Doorbell 2K (Newest Model)"… "price":"99.99"` (https://ring.com/products/battery-doorbell-2nd-gen). Ring Solo is still $49.99 a year (https://ring.com/plans, read 12-05). Today's maker-store figure is therefore $99.99 + 3 × $49.99 = **$249.96**.
* **Why it matters.** The title carries no date. Answer engines lift numbers from titles and boxes as current facts, and Perplexity and AI Mode weight freshness.
* **The page is stale around it too.** The H2 "Should you buy now or wait for Black Friday?" still answers "wait for November 19 to 30" (`posts/2026-11-video-doorbells-without-a-subscription/post.src.html:304-305`). The bottom line says the same (`:384`). The box says "Prices checked November 11, 2026".
* **Fix (today, before anything else on this post):**
  1. Re-check the non-Amazon prices: Target, Best Buy, the maker stores and ring.com.
  2. Make the title free of sale prices, for example "eufy E340 vs Reolink PoE vs Aqara G410 vs Tapo D225: No-Fee Doorbells vs Ring's $249.96 3-Year Cost (Dec 2026)". Use this only if the re-check confirms $99.99. Otherwise use a title with no number: "…vs Ring + Ring Solo: the 3-Year Cost".
  3. Rewrite `verdict-boxes.json:13` with the formula and its date: `["3-year cost", "eufy E340: $119.99 total (Target, Nov 11, 2026). Ring Battery Doorbell 2K + Ring Solo: $99.99 + 3 × $49.99 = $249.96 (ring.com, December 5, 2026)."]`.
  4. Replace the Black Friday H2 with "Should you buy a video doorbell now or wait?" and December data.
  5. Add a "What changed" line (see M3).

### MAJOR

**M1. The humidifier post's FAQPage JSON-LD is malformed.**
* **What is wrong.** The first Question's `name` starts "What they praise\n\nVornado Evap40: 4.4 of 5 from 263 reviews at Home Depot…" and runs through half the page. The real first question, "Do I need distilled water for my humidifier?", is lost. Every Bing and LLM parser that reads FAQPage gets a nonsense Q&A.
* **Cause.** `scripts/seo_layer.py:57` slices from the *first* "Quick answers" string. In this post that string first appears in body text (`post.src.html:165`: "we mention it in the Quick answers"). The lazy `(.*?)</h3>\s*<p>` on line 58 then spans from the first `<h3>` to the next `</h3><p>`.
* **Scope.** Only this post is affected among the 48 (`posts/*/post.html` scanned).
* **Fix (`seo_layer.py:57-58`):**
```python
qa = t[t.index(">Quick answers</h2>"):] if ">Quick answers</h2>" in t else ""
faq = re.findall(r"<h3[^>]*>((?:(?!</h3>).){1,200}?)</h3>\s*<p>(.*?)</p>", qa, flags=re.S)
```
  Then rebuild and republish only this post. Also add a guard to `check_post.py` that fails a FAQ question longer than 150 characters or containing a newline.

**M2. None of the 49 question H2s in the four posts meets the answer-first rule.**
* **What is there.** Each question H2 opens with one bold verdict sentence (`seo_layer.py` step 4). These sentences are good, direct answers. But most are 14–46 words long, only 7 of 49 carry a date, and 33 of 49 name no source. The source and date sit in the second paragraph, so a passage retriever that takes the first paragraph gets an unattributed claim.

| Post | Question H2s | 40–60 words | Has a number | Names a source | Has a date |
|---|---|---|---|---|---|
| CREAMi | 12 | 2 | 4 | 3 | 0 |
| Doorbell | 9 | 0 | 3 | 3 | 0 |
| Humidifier | 14 | 0 | 8 | 6 | 3 |
| SAD lamp | 14 | 2 | 11 | 4 | 4 |

  These are heuristic counts from my scratch script: a source is a named organization, store or "manual"; a date is a month and year. "Price check: is today's price a good one?" is included in the counts but is boilerplate.
* **Typical near-miss.** SAD lamp, "What did the 24-device lab test find?": "Seven of 24 devices reached 10,000 lux at their maker's own recommended distance, and only three of those seven also met every clinical criterion." This is a strong, unique number, but it names no study and no year. A model either cites it without attribution or skips it for a page that names Oldham et al. 2019.
* **Fix:**
  1. Keep the bold sentence and append one attribution sentence inside the same `<p>`. Examples are in section 3.
  2. Add a **warning**, not a failure, to `check_post.py` (see the spec in section 4). The rule post-dates all 48 posts, and a hard failure would block every rebuild.
  3. Retrofit on improve days, highest Search Console impressions first.

**M3. The freshness signals contradict each other on all 8 posts touched today, and the "What changed" rule was not applied.**
* **The four dates on the CREAMi page:**
  * Visible byline: "Published November 30, 2026 · Updated November 30, 2026".
  * Our Article JSON-LD: `dateModified: 2026-11-30`.
  * Blogger's BlogPosting: `dateModified: 2026-12-05T06:35:03-05:00`.
  * Sitemap: `lastmod 2026-12-05T11:35:03Z`.
  
  The other three posts show the same split. The sitemap has eight posts with `lastmod` 2026-12-05.
* **The rule exists but was skipped.** `daily/README.md:120` ("When a post is updated, add one line under the byline: 'What changed in this update: …'") was added today. None of the four posts has the line, although their title (the `<title>` and BlogPosting headline) and a new summary box changed. Google uses `lastmod` only when it is "consistently and verifiably accurate", and AI engines read visible dates.
* **Fix.** The title and the box are a real, visible change, so record them honestly without pretending the prices were re-checked:
  * In `brand/seo-configs.json`, set `"updated": "December 5, 2026"` on the eight posts. The Article `dateModified` then matches Blogger's.
  * Under the byline, add: `<p style="font-size:14px;color:#555;"><em>What changed (December 5, 2026): new title with model numbers and a 3-second verdict box. Prices and facts are unchanged from the check on <Month D, YYYY>.</em></p>`
  * Implement the line in `seo_layer.py` step 1 from a new config key `"changed"`, so it cannot be forgotten.

**M4. The YouTube entity is split: every post sends readers to a different channel from the one in our markup.**
* **The footer button.** Every post's "YouTube" button goes to `https://www.youtube.com/@ubuntu29` (`scripts/assemble_post.py:368`; live on all four). That handle resolves to the channel "UBunTu 노을", `UCqSAJV1MDv3l0lIebQbEL7Q`.
* **Everything else.** The embedded Verdict Picks Toon Short on the doorbell post (BHhCXHFNCfo, oEmbed author "Prof H Lab") and its subscribe link (`channel/UC_U8SBTCVsVrJc-yyBuv4-Q`) point to Prof H Lab. So do the About page's Organization and Person `sameAs` (`brand/pages/about.html:57` → `@profhlab`, live).
* **Blogger's author entity.** The BlogPosting author is still "Ubuntu" (research action 2, owner, pending).
* **Effect.** Two YouTube entities and two authors appear on one page. Entity resolvers (Bing's guidelines ask for "consistent entity names") cannot tie the blog to the channel that carries its videos.
* **Fix:**
  * `assemble_post.py:368`: `"youtube": "https://www.youtube.com/@profhlab"`.
  * For the 48 posts already published, add a publish-time swap next to `favorites_line` in `publish_blogger.py` (`html.replace('https://www.youtube.com/@ubuntu29"', 'https://www.youtube.com/@profhlab"')`), so no rebuild is needed.
  * On `brand/pages/follow.html:11,29`, either call @ubuntu29 Noeul's separate dog channel or drop it.
  * The owner should still rename the Blogger display name to "Prof. H" (research action 2.1).

**M5. Model names differ between the title, the headings, the table and the JSON-LD.** The rule at `daily/README.md:120` asks for identical names.

| Post | Problem | Fix |
|---|---|---|
| CREAMi | The title names the NC301, NC501 and NC701, but the family pick in the verdict, the cards and the bottom line is the **NC601** XL Gen 2. The NC501 is the "skip unless $200" model. Queries such as "NC601 vs NC501" match the body but not the title. | "Ninja CREAMi NC301 vs NC601 XL vs NC501 Deluxe vs NC701 Swirl (2026): The Pints Don't Fit Each Other" (86 characters). Also name the models in the spec H2: "How do the NC301, NC601, NC501 and NC701 compare, spec by spec?" |
| Doorbell | The title has "Reolink" with no model. The body uses "Reolink PoE", the card says "Reolink Video Doorbell PoE", and Best Buy sells it as D340P. | Use "Reolink Video Doorbell PoE" everywhere and add "(D340P at Best Buy)" once in the card and the table. |
| Humidifier | The title names no model. The table says "Honeywell HEV320B", the ItemList "Honeywell Cool Moisture Humidifier (HEV320B)". | Make "Honeywell HEV320B" and "Levoit LV600HH" the canonical short names, and put the LV600HH in the title or H2 that owns the $26–$130 figure (section 3). |
| SAD lamp | The title and table say "Carex Day-Light Classic Plus" and the ItemList adds "(DL93011)". The table lists seven lamps; the ItemList has four. | Add "(DL93011)" to the table row. Leaving the ItemList at four is fine, since it lists the cards. |
| All four | Article `headline` is `cfg["list_name"]` (`seo_layer.py:70`), e.g. "Ninja CREAMi vs Deluxe vs Swirl". It differs from the `<title>` and from Blogger's BlogPosting headline. | `"headline": cfg.get("title", cfg["list_name"])[:110]`, with the current title stored in `seo-configs.json`. Add `"description"`, `"about"` and `"@id"` as research action 8c specifies. That is still pending. |

**M6. The humidifier post gives two different headline numbers.**
* The title, the verdict box, the Key takeaways and the table say **$26 to $130 a month**, which is the LV600HH figure.
* "Vera's 10-second verdict" and "The bottom line" say **$15 to $130**, which starts from the Classic 300S's $14.77.
* Both are right, but a model that sees two ranges for one question either hedges or picks the one without a model name. Fix the bottom-line sentence to: "If you follow the EPA's advice with an ultrasonic humidifier, budget about $15 a month for distilled water with a Levoit Classic 300S and $26 to $130 with a Levoit LV600HH (our math, December 2, 2026)." Fix Vera's line the same way.

**M7. The page description on all four posts misstates our method.**
* **What is live.** There is no `<meta name="description">`, so `og:description` falls back to the blog-wide sentence: "Verdict Picks compares every brand, distills thousands of Amazon reviews…" (live on all four, 12-05). Answer engines and Bing use this as the one-line summary of what the site does. It contradicts the posts ("owner reviews at stores other than Amazon") and the Associates rules.
* **Already tracked.** The task is in `daily/chrome-tasks.md:31` and research action 10 [Owner], but it is still live.
* **Fix (blogger.com → Settings → Meta tags):** blog description "Verdict Picks compares makers' specs, published lab tests, recall records and owner reviews at US stores, and gives one dated verdict per product." Then paste the per-post search descriptions from `post-meta.md`. The humidifier one already exists.

### MINOR

**m1. Make the verdict box self-contained when it is quoted out of context.**
* **Good already.** The box has a dated "Prices checked" stamp and labelled lines, and it sits in the first ~150 words of the body.
* **Missing subject.** The humidifier box's lead line is "Top pick: Honeywell HEV320B (evaporative, wick): it runs on tap water…", which never says "humidifier". Quoted on its own, it does not say what it is the top pick for.
* **Unsourced lines.** Some lines have no source or date: the doorbell "3-year cost" line, the CREAMi "Pint trap" line (the source is SharkNinja's listing), and the humidifier "Running cost" line.
* **Fix in `scripts/verdict_box.py:20`:**
  * Add an optional `"category"` key and render `Our top {category} is the {pick}: {why}`.
  * Give the box `id="verdict"` so it can be linked.
  * Reuse that sentence as Article `"description"`.
  * Require every line to end with "(source, date)" (spec, rule 4).

**m2. Two verdicts with two names.** The "⚡ The 3-second verdict" box is followed ~18–20 KB of HTML later by an H2 "Vera's 10-second verdict" whose text appears twice in the DOM (bubble and caption). Its numbers can differ from the box (M6). Make Vera's block a non-heading figure (`<p>` with a caption) and have it repeat the box's numbers.

**m3. Headings with no entity are weak chunk anchors.** Examples: "What is the catch?" (doorbell), "What do the experts say?" (humidifier, SAD lamp), "What do owners complain about?" (doorbell), and "Which videos show the difference best?" (CREAMi, humidifier). Retrievers chunk by heading, and a chunk titled "What is the catch?" has no subject. Use "What's the catch with a no-subscription doorbell?", "What do the EPA, RTINGS and Mayo Clinic say about humidifier water?" and so on.

**m4. The Korean summary has no language tag.** The `<details>` "한국어 요약 (Korean summary)" block sits in the first ~1,700 words of each `lang='en'` page. Add `lang="ko"` to the `<details>` in `seo_layer.py` step 3, so parsers do not treat it as English text.

**m5. "Price check: is today's price a good one?" repeats on every post.** It is a question H2 with a 77-word boilerplate answer. Rename it "Price check: our buy lines" (not a question), or exempt it from the answer-first check.

**m6. The SAD lamp "What we checked" line can be misread.** It reads "7 reached 10,000 lux… and 7 (a different seven) met all three clinical criteria", while the H2 answer says "only three of those seven also met every clinical criterion". Both are correct (the overlap is X1, X4 and X6, per `post.src.html:124`), but "a different seven" can be read as no overlap. Write instead: "7 reached 10,000 lux…; 7 met all three clinical criteria; only 3 did both (Oldham, Oldham & Desan, 2019, Table 1)".

**m7. Still live from the research backlog (not new):**
* The post title is an `<h3 class='post-title entry-title'>`, and the only `<h1>` is the blog name (action 15).
* Blogger's BlogPosting has publisher "Blogger" (action 2).

**m8. Two facts in `research/search-ai-visibility-2026-12.md` are out of date.** Both come from Google's 2026-12-01 post cited above.
* **Line 55** says the Generative AI performance report is "impressions only". Google: "Starting today, sites globally can see clicks and click-through rates from Search AI features, including AI Overviews and AI Mode, alongside impressions", plus new "query groups" and impression-share reports. Action 5 (line 170) should log AI clicks and CTR in `daily/traffic-log.md`, not impressions only.
* **Line 63** says Search profiles are for US creators and "not reachable for us yet". Google: "Search profiles are rolling out worldwide… eligible creators and publishers around the world can now claim their profile". Publishers are named. The owner should try claiming a profile for Verdict Picks and Prof. H before writing this off. If it works, the profile URL goes into the About page `sameAs`.

---

## 2. Post-by-post: what an answer engine would extract today

| Likely query | Passage a model would lift (first paragraph or FAQ) | Would it cite us? |
|---|---|---|
| "ninja creami vs deluxe difference" | FAQ: "The Deluxe (NC501) and its 2026 successor, the XL Gen 2 (NC601), use 24-ounce tubs instead of 16-ounce pints, have 11 programs instead of 7…" (55 words, model numbers) | **Likely.** This is the best passage of the four: specific, with model numbers, and not stated this way elsewhere. Adding "(SharkNinja owner's guides)" would make it attributable. |
| "which ninja creami should i buy" | H2: "Pick by how many people share a pint and whether you want soft serve…: the 7-in-1 for one or two, the XL for a family, the Swirl for soft serve." | **Weak.** No model numbers, source or date. Rewrite: "…the 7-in-1 (NC301, $199.99 at Target, November 30, 2026) for one or two, the XL Gen 2 (NC601) for three or four, as SharkNinja itself pitches them…" |
| "video doorbell without subscription" | H2: "eufy, Reolink, Aqara and Tapo save video locally with no plan; Nest keeps three hours of events; Ring keeps nothing…" | **Likely**, but the page is dated Nov 11 and still says "wait for Black Friday" (B1). |
| "ring doorbell cost over 3 years" | Title and box: "$189.96" | **Should not be cited, but may be.** The figure is wrong at ring.com's price of 12-05 (B1). |
| "humidifier distilled water cost per month" | H2: "For a 6-liter ultrasonic humidifier, $26 a month at 8 hours on cool mist and up to $130 on warm mist around the clock, at Walmart's $1.37 a gallon." | **Very likely.** This is the strongest original number of the four, and it shows its formula. It is held back by the missing model name and date in the first sentence, the $15-vs-$26 conflict (M6) and the broken FAQ markup (M1). |
| "how far should a sad lamp be from your face" | H2: "…about 12 to 14 inches for the Carex lamps, 24 inches for the NorthStar 10,000, and 6 inches for the small Verilux lamps." | **Likely for AI Overviews.** This is a health topic, so engines will prefer Mayo, NIMH and Yale. Our edge is the per-model distance, so name Yale's measurement in the first sentence. |
| "do 10000 lux lamps really give 10000 lux" | H2: "Seven of 24 devices reached 10,000 lux…" | **Likely with attribution.** The first sentence must name "a 2019 test by Yale and University of Rochester researchers (Oldham et al.)". |

**Verdict-box text as a whole:**
* Doorbell and SAD lamp: citable. The SAD box is the best of the four: it gives the source (Yale), the measured number, the study and the sample.
* CREAMi: citable.
* Humidifier: needs the subject noun (m1).
* Doorbell: wrong today (B1).

---

## 3. Rewritten example passages: humidifier post

Every number comes from the post itself (`posts/2026-12-humidifier-distilled-water-monthly-cost/post.html`). Word counts are under 60 and there are no links; links go in the next paragraph. The first sentence can stay bold.

**Verdict box** (`brand/verdict-boxes.json:11`, with the new `category` key from m1):
```json
{"category": "humidifier for a bedroom this winter",
 "pick": "Honeywell HEV320B (evaporative, wick)",
 "why": "it runs on tap water without white dust, so it never needs distilled water.",
 "lines": [
  ["Price line", "$49.95 at Honeywell's store (list $68.95) and $52.99 at Sylvane, December 2, 2026."],
  ["Running cost", "A Levoit LV600HH ultrasonic on the distilled water the EPA advises: $26 to $130 a month (Levoit's rated output, Walmart's $1.37 a gallon, December 2, 2026). A wick model on tap water: about $4 to $16 a month in wicks (Honeywell and Vornado stores)."],
  ["Model-number trap", "Order the black HEV320B: Honeywell's store lists the white HEV320W as discontinued (December 2, 2026)."]],
 "checked": "December 2, 2026", "anchor": "math"}
```
Rendered lead line: "Our top humidifier for a bedroom this winter is the Honeywell HEV320B (evaporative, wick): it runs on tap water without white dust, so it never needs distilled water."

**H2 "How much does distilled water cost a month in a humidifier?"** (55 words)
> A 6-liter Levoit LV600HH ultrasonic humidifier on distilled water costs about $26 a month at 8 hours a night on cool mist, $43 on warm mist and $130 on warm mist around the clock. That is Levoit's rated output of 300 and 500 mL an hour times Walmart's $1.37-a-gallon distilled water, checked December 2, 2026.

**H2 "Which humidifier is cheapest to run over three winters?"** (60 words)
> The Honeywell HEV320B wick humidifier: about $95 to $140 over three four-month winters for its $49.95 price at Honeywell's store plus Filter C wicks every 30 to 60 days, before electricity Honeywell does not publish. A Levoit LV600HH on distilled water costs $432 or more on cool mist and about $800 on warm mist (our math, December 2, 2026 prices).

**H2 "Is humidifier white dust harmful, and does tap water really cause it?"** (59 words)
> Yes, hard tap water causes it. In RTINGS' white-dust study (updated October 1, 2026), an ultrasonic humidifier on 120 ppm tap water pushed fine particles past 50 µg/m³ within 35 minutes, against about 4 µg/m³ on distilled water; evaporative models on tap water showed no noticeable rise. The EPA (April 29, 2026) calls the health effects not fully understood.

**H2 "Who should buy which humidifier, who should wait, and who should skip?"** (60 words)
> Buy an evaporative (wick) humidifier such as the Honeywell HEV320B if your room reads under 30% and your water is hard. Buy an ultrasonic such as the Levoit Classic 300S only if you will spend about $15 a month on distilled water (our math, December 2, 2026). Skip buying if a hygrometer already reads 30% to 50%, Mayo Clinic's range.

**H2 "Have any of these humidifiers been recalled?"** (49 words)
> No. On December 2, 2026 we searched the CPSC recall database for the Honeywell HEV320B, Vornado Evap40, Vicks V750, Levoit Classic 300S and Levoit LV600HH and found no recall, and our search of CPSC records from January 2025 to late November 2026 found no humidifier recall of any brand.

**H2 "When should you buy a humidifier?"** (56 words)
> Now, if a hygrometer reads under 30%. On December 2, 2026 the Honeywell HEV320B was $49.95 at Honeywell's store, 27% under its $68.95 list, and the Levoit Classic 300S was $60 at Walmart against a $79.99 list: already at or near the 20% to 25% sale prices we found at Target, Best Buy and smaller dealers.

**H2, renamed (m3): "What do the EPA, RTINGS and Mayo Clinic say about humidifier water?"** (60 words)
> Ultrasonic humidifiers such as the Levoit Classic 300S and LV600HH need low-mineral water, and if you will not buy it, choose an evaporative model. The EPA (page updated April 29, 2026), RTINGS' white-dust study (October 2026), Mayo Clinic and Consumer Reports all say so; HouseFresh (November 24, 2026) puts distilled water for two ultrasonics at $32.57 to $39.09 a season.

**Bottom line, first sentence (M6):** "If you follow the EPA's advice with an ultrasonic humidifier, budget about $15 a month for distilled water with a Levoit Classic 300S and $26 to $130 with a Levoit LV600HH (our math, December 2, 2026)."

**Under the byline, when republished:** "What changed (December 5, 2026): new 3-second verdict box and answer-first summaries; prices and figures unchanged from the December 2 check."

**Article JSON-LD** (`seo_layer.py:70`, adding research action 8c):
```json
{"@type":"Article","@id":"https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html#article",
 "headline":"Humidifier Distilled Water Cost: $26 to $130 a Month vs Tap-Water Wick Models (2026 Math)",
 "description":"Our top humidifier for a bedroom this winter is the Honeywell HEV320B (evaporative, wick): it runs on tap water without white dust, so it never needs distilled water.",
 "about":[{"@type":"Product","name":"Honeywell HEV320B","brand":{"@type":"Brand","name":"Honeywell"}},
          {"@type":"Product","name":"Levoit LV600HH","brand":{"@type":"Brand","name":"Levoit"}},
          {"@type":"Product","name":"Levoit Classic 300S","brand":{"@type":"Brand","name":"Levoit"}},
          {"@type":"Product","name":"Vornado Evap40","brand":{"@type":"Brand","name":"Vornado"}},
          {"@type":"Product","name":"Vicks V750","brand":{"@type":"Brand","name":"Vicks"}}],
 "datePublished":"2026-12-02","dateModified":"2026-12-05", "author":{"@id":"https://acts39.blogspot.com/p/about-verdict-picks.html#prof-h"}}
```
Do not add `offers`, `aggregateRating` or `review`: those are retailer numbers, and the Amazon rules apply.

---

## 4. Spec for the daily routine (add to `daily/README.md` section 4)

1. **Answer paragraph.** Under every question H2 (except the Price check H2), the first `<p>` is 40–60 words with no links.
   * Sentence 1 is the bold direct answer. It names the product with its model number, or the category, and gives the number with its unit.
   * Sentence 2 gives the attribution: "(Source, Month D, YYYY)", or "our math from <inputs> (Month D, YYYY)".
2. **Headings carry the entity.** Every H2 names the product or the category ("…with a wick humidifier?"), never just "What is the catch?".
3. **One canonical name per product.** It is "Brand Model" (e.g. "Levoit LV600HH"), taken from `cards.json` `name` plus the model number, and used identically in the title, the table's first column, the verdict box, the card, the ItemList and Article `about`. The title names every model the verdict recommends.
4. **Verdict box.**
   * The lead line is a full sentence: "Our top {category} is the {pick}: {why}".
   * Every line ends "(source, date)".
   * Every `$` figure in the box also appears in the title, the Key takeaways or the body with the same value. A second range for the same quantity must name its model.
5. **No sale-dependent number in a title.** A title number must hold at list price or carry its month ("…(Dec 2026)"). A time-bound section ("wait for Black Friday", "Prime Day") gets an `"expires"` date in `daily/queue.json`. Improve days fix expired posts first.
6. **Freshness.**
   * When the title, the box, prices or verdicts change: bump `updated` in `seo-configs.json` and fill a `"changed"` line, which `seo_layer.py` prints under the byline.
   * Never republish without a change (research action 9).
   * Article `dateModified` equals `updated`.
7. **JSON-LD.**
   * Article `headline` is the post title.
   * `description` is the verdict-box lead sentence, also used as the Blogger search description.
   * `about` lists the products.
   * FAQPage is built only from H3s after `>Quick answers</h2>`.
8. **Checks (`scripts/check_post.py`, warnings first):**
```python
SRC = r"\b(EPA|EIA|CPSC|FDA|NIMH|Mayo|Yale|Cleveland Clinic|RTINGS|Consumer Reports|manual|maker|store|Target|Walmart|Best Buy|Costco|Home Depot|our math|our count|study)\b"
DATE = r"\b(January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2}, )?20\d\d\b"
for m in re.finditer(r'<h2[^>]*>([^<]*\?)</h2>\s*<p[^>]*>(.*?)</p>', raw, flags=re.S):
    if m.group(1).startswith("Price check"): continue
    p = m.group(2); n = len(re.sub(r"<[^>]+>", " ", p).split())
    miss = [k for k, bad in (("40-60 words", not 40 <= n <= 60), ("number", not re.search(r"\d", p)),
            ("source", not re.search(SRC, p)), ("date", not re.search(DATE, p)), ("no links", "<a " in p)) if bad]
    if miss: warns.append(("answer-first: " + ", ".join(miss), m.group(1)))
# hard fail: a broken FAQ entry
for q in re.findall(r'"@type":"Question","name":"(.*?)","acceptedAnswer"', raw):
    if len(q) > 150 or "\\n" in q: fails.append(f"FAQ question malformed: {q[:60]}…")
```
9. **Favorites.** Keep the plain deeplink. Do not add Google's JavaScript button (it adds a script for no gain on Blogger). If a custom domain is adopted, change `q=`.

---

## 5. What is good and should stay

* **Original, dated, computed numbers** that answer engines lack elsewhere: the distilled-water cost with its formula, the 24-device and 6-of-40 SAD lamp counts, the doorbell 3-year table (once it is re-priced), and the CREAMi pint-compatibility matrix. These are the "original information" that wins citations.
* **Honesty lines** that LLMs treat as trust signals: "we did not test these lamps ourselves", "That is our physics estimate, not a measurement", "Two honest limits", and the correction of a misread RTINGS result.
* **The verdict box itself**, and its position in the first ~150 words, with a "Prices checked" date and a model-number trap. Keep it; make it self-contained (m1).
* **The Quick answers sections:** 39 of 40 FAQ answers are crisp, 25–64 words long and question-phrased. They are the most extractable text on the site. Fix only the humidifier markup (M1).
* **Real `<table>`s with `<th>`**, the dated non-Amazon prices, CPSC checks with a date, and the "not medical advice" line on the SAD lamp post.
* **Crawlability:** all AI search bots get a 200, `robots.txt` is permissive, and the sitemap is current.
* **The Favorites deeplink** is correctly formed and worded; only the owner's signed-in check remains.
