# Search and AI-search visibility: what is new or missing — December 2026 (Verdict Picks)

Compiled 2026-12-05. This file adds to `research/seo-ai-search-2026-09.md` and `research/strategy-2026-10-traffic.md` and does not repeat them. Inputs: a live check of the blog with curl from this environment on 2026-12-05 (blogspot.com was reachable today), the repository (`scripts/seo_layer.py`, `scripts/author.py`, `scripts/publish_blogger.py`, `.github/workflows/bing-submit.yml`, the newest post `posts/2026-12-sad-lamp-10000-lux-distance`), the GitHub Actions log of the Bing workflow, and web research.

**Source labels.** **[Google]**, **[Bing]**, **[OpenAI]** and **[Perplexity]** mean the vendor's own page; a page read directly on 2026-12-05 is marked "read". **[3rd]** = trade press (Search Engine Roundtable, Search Engine Journal, PPC Land and similar) reporting on an official change. **[vendor]** = a study by a company that sells SEO or AI-visibility services (methods unaudited; treat as directional). Dates are publication dates; "undated" = the page shows none.

**Action labels.** **[Session]** = a Claude session can do it in this repository (post templates, `scripts/seo_layer.py`, assemble/publish scripts, `brand/pages/*.html`, theme snippets written out for the owner). **[Owner]** = needs the owner's signed-in Blogger, Search Console, Bing, YouTube or GitHub settings. **DONE** = already in the repo or on the live site: do not redo it. **PENDING** = recommended in September or October, and the live check shows it is still not done.

---

## 1. Live check, 2026-12-05 (what the crawlers see today)

| Check | Result | Verdict |
|---|---|---|
| `robots.txt` | Blogger default: `User-agent: *` → `Disallow: /search`, `Disallow: /share-widget`, `Allow: /`; only `sitemap.xml` listed | OK. `sitemap-pages.xml` is not listed (see action 11) |
| AI crawler user agents (OAI-SearchBot, PerplexityBot, bingbot, ClaudeBot) | All got HTTP 200 and the full page | OK, nothing blocks them |
| `sitemap.xml` | 48 post URLs, each with `<lastmod>` | OK |
| `sitemap-pages.xml` | 14 pages; 8 hub/tool pages have `lastmod` of today because `--hubs-only` re-PUTs them every day | Weakens lastmod trust (action 9) |
| Canonical, RSS and Atom feed links | Present on home and posts; the feed carries full post bodies | OK |
| `max-image-preview:large` | **Missing** on home and posts | PENDING since October (action 4) |
| `twitter:card` | **Missing** | PENDING since September (action 4) |
| Custom robots header tags | Not enabled: archive pages such as `/2026/11/` and label pages carry no `noindex` | PENDING since October (action 4) |
| Post `<meta name="description">` | Missing on 4 of 5 sampled recent posts, so `og:description` falls back to the blog-wide description | Search-description backlog (action 10) |
| `og:image` on a post | `blogger_img_proxy` copy of the hosted `cover.jpg`, at 1200×630 | DONE (GitHub Pages hosting fixed the `data:` URI problem from October) |
| Blogger's own BlogPosting JSON-LD (on every post, and 6× on the home page) | `"author": {"@type":"Person","name":"Ubuntu"}`, `"publisher": {"name":"Blogger"}` | **New finding, conflicts with our Article JSON-LD (author Prof. H)** (action 2) |
| Our Article / ItemList / FAQPage JSON-LD | Present in the post body (47 posts Article, 48 ItemList, 45 FAQPage) | DONE |
| Visible byline | Theme author line hidden; our in-body byline names Prof. H | DONE |
| Post title heading | Blog name is the only `<h1>`; the post title is an `<h3>` | Minor (action 15) |
| WebSite / Organization schema on the home page | None | Missing (actions 4 and 8) |
| Bing URL submission workflow | Runs daily and succeeds, but the 2026-12-04 log says `BING_WEBMASTER_API_KEY is not set yet: nothing to do` | **Has never submitted a URL** (action 1) |
| YouTube channel linked from every post | Handle `@ubuntu29` | Same entity mismatch as "Ubuntu" (action 2) |

---

## 2. What changed, October to early December 2026

**Google ranking**
* **September 2026 spam update:** started in September, phase two from 2026-09-30, finished in October. [3rd] https://www.seroundtable.com/google-september-2026-spam-update-done-42235.html (Oct 2026). Glenn Gabe's case studies of the earlier August 2026 spam update show programmatically built Amazon affiliate sites losing heavily. [3rd] https://gsqi.com/marketing-blog/august-2026-google-spam-update-case-studies/ (2026).
* **November 2026 core update:** ran 2026-11-10 to 2026-11-24. Google published no focus for it. [Google] https://status.search.google.com/incidents/WLxcJyC6jMWMfryxsKMc
  * Tracker reports say templated "best X" roundups without original testing or product data fell, while hands-on reviews and comparisons gained. SISTRIX reported broken tracker data on 11-18 and found no sector hit harder in the UK. [vendor/3rd] https://ppc.land/look-alike-pages-hit-hardest-in-googles-november-update-consultants-say/ and https://rheinwunder.com/en/seo-news/google-november-2026-core-update/ (Nov 2026).
* **December 2026 core update:** pre-announced on 2026-11-24 for "December 2026", start date not yet given (no confirmed start found as of 12-05).
  * Its stated focus is ranking relevant content "including for longer and more complex questions", plus better personalized results for signed-in users.
  * This is the first core update notice to name a focus.
  * Sources: [Google] https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X; [3rd] https://www.searchenginejournal.com/google-december-2026-core-update/ and https://www.seroundtable.com/google-december-2026-core-update-preannounced-42615.html (Nov 24, 2026).
* **Site reputation abuse:** an EEA-only change to how manual actions apply, from 2026-08-30. [Google] https://developers.google.com/search/blog/2026/08/update-site-reputation-policy (Aug 2026). Not applicable to us: we do not host third-party content.

**Google documentation (October 2026)** [Google, read 12-05] https://developers.google.com/search/docs/fundamentals/creating-helpful-content (undated page; changes reported Oct 2 and Oct 6, 2026 by [3rd] seroundtable.com 42218 and 42238)
* New **deceptive authorship** paragraph: "avoid using deceptive authorship information … Fabricating creator profiles (such as by using AI-generated headshots, made-up names, or false credentials … Any form of deception makes a page untrustworthy to both users and our automated quality systems."
* New **main content** section: main content includes headings, tables, tools and tabbed or expanded sections.
* New section on the four rater attributes of main content: **effort, originality, talent or skill, accuracy**.
* **AI-generated content guidance** (reported 2026-10-01): "It is critical to manually factcheck and review all AI-generated content for accuracy and trustworthiness before publishing." [3rd] https://www.seroundtable.com/google-updates-ai-content-guidelines-factcheck-review-42217.html
* **Reviews guidance** (read 12-05, undated): 14 practices, including measurable results, alternatives and who each suits, changes from earlier versions, linking to several sellers, justifying every "best for" pick with first-hand evidence, and ranked lists that are useful on their own. https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews

**Google AI features and Search Console**
* **AI controls and reporting:** since 2026-08-31, every site has a Search Console toggle to exclude its content from AI Overviews, AI Mode and AI Overviews in Discover (as links or for grounding), and the Generative AI performance report (impressions only) is live globally. [3rd] https://www.seroundtable.com/google-search-console-generative-ai-tools-live-41984.html (Sep 1, 2026); help page https://support.google.com/webmasters/answer/16908024
* **Favorites, 2026-12-01:** Favorites replaced both "Preferred sources" and Discover "Follow".
  * Favorited sites appear more often in Top Stories, and as a badged supporting link in **AI Mode and AI Overviews** for that reader.
  * "Only domain-level and subdomain-level sites are eligible."
  * Button: `<script async src="https://news.google.com/swg/js/v1/publisher.js"></script>` + `<div google-favorites-btn></div>`.
  * Deeplink: `https://www.google.com/preferences/favorites?q=<site>`.
  * For AI Mode/AI Overviews, the site must be "included in Search generative AI features in Search Console".
  * Sources: [Google, read 12-05] https://developers.google.com/search/docs/appearance/favorites; [3rd] https://seroundtable.com/google-favorites-combines-preferred-sources-and-follow-42647.html (Dec 1, 2026). Trade press reported duplicate-entry bugs at launch, and an older attribute (`google-add-preferred-source-btn`) is quoted in some coverage; use Google's.
* **Search profiles:** US creators; the follower bar was reportedly lowered to 10,000 on YouTube/Instagram/X/TikTok (Sep 16, 2026, unconfirmed). Favoriting a profile boosts its linked content in Discover and Search. [Google] https://developers.google.com/search/docs/appearance/search-profiles; [3rd] https://ppc.land/googles-10-000-follower-search-profiles-surface-in-spain-unannounced/. Not reachable for us yet.
* **Universal Cart** (multi-merchant cart and checkout in Search and Gemini, US) launched 2026-10-15. AI Mode is testing shopping units that blend organic and sponsored products. [3rd] https://www.seroundtable.com/universal-cart-google-search-42312.html (Oct 2026); seroundtable.com 42402 (Nov 2026). Implication (inference): Google keeps the purchase click, so our value is being the cited evaluation, not the last click.
* **AI training control:** Google plans to honour an IETF AIPREF "policy token" in robots.txt in 2027. The same post says "Websites that specifically allow Google-Extended are eligible to appear in responses" in Gemini Apps grounding. [Google] https://developers.google.com/search/blog/2026/10/ai-training-control (Oct 30, 2026). Not mentioned: AI Overviews and AI Mode, which Google-Extended does not affect.
* **AI Overviews reach:** more than 80% of searches had an AI Overview (Nov 2026). [3rd] https://www.seroundtable.com/over-80-of-google-searches-have-ai-overviews-42372.html
* **Discover:** a Google job post (Oct 13, 2026) describes turning Discover into a "hyper-personalized concierge" that keeps "human voices and sources" central. No Discover core update since February 2026. [3rd] https://www.seroundtable.com/google-discover-hyper-personalized-concierge-experience-42276.html

**Bing and Copilot**
* **Webmaster Guidelines rewrite** (late Feb/Mar 2026) [3rd] https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/568442/ (2026). The guidelines now:
  * name GEO, defined as eligibility for grounding and citation in AI answers;
  * recommend one topic per URL, stating facts directly, "clear and consistent entity names", and essential information near the top;
  * warn that "large-scale content generated without oversight, quality control, or editorial review" may be excluded from indexing;
  * say NOARCHIVE blocks Copilot use and NOCACHE limits it to title and snippet.
* **AI Performance report:** still a preview. June 2026 added Intents, Topics, Citation Share and Compare. [Bing] https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare
* **URL submission:** Bing recommends IndexNow first. The Adaptive URL Submission API "remains supported" (Bing post, updated Nov 2025). SOAP/POX endpoints were reportedly retired 2026-08-31 [3rd]. Our workflow already uses the JSON endpoint (`ssl.bing.com/webmaster/api.svc/json/`), so it is unaffected.

**ChatGPT, Perplexity, Gemini**
* **OpenAI crawlers** [OpenAI, read 12-05, undated] https://developers.openai.com/api/docs/bots:
  * OAI-SearchBot controls inclusion in ChatGPT search; opted-out sites are not shown.
  * GPTBot is training only.
  * ChatGPT-User makes user-triggered fetches.
  * robots.txt changes take about 24 h.
* **Shopping in ChatGPT** [OpenAI, read 12-05] https://help.openai.com/en/articles/11128490:
  * Products come from "structured metadata from first-party and third-party providers" (merchant feeds, Shopify Catalog).
  * Review summaries are "based on reviews from public websites" and are not verified.
  * Product results "are not ads".
  * Publishers are not named. Our realistic route is to be one of the "public websites" whose review text is summarised and cited.
* **ChatGPT and Bing:** Bing's index was confirmed as "an important" ChatGPT search source in 2024. Tests in 2025 showed a Google fallback. There is no 2026 confirmation of an independent OpenAI index. [3rd] https://www.seroundtable.com/bing-powers-chatgpt-search-38345.html (2024); https://searchengineland.com/guide/chatgpt-using-google-search (2025). Being in Bing is still the cheapest insurance.
* **Perplexity** [Perplexity, read 12-05, undated] https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md: PerplexityBot surfaces and links sites and is not used for training. Perplexity-User "generally ignores robots.txt rules".
* **Who gets cited (2026)** [vendor]:
  * YouTube makes up more than a fifth of citations among AI Mode's top 50 domains (Ahrefs, July 2026), and appears in 76% of AI Overview answers in a 257-question sample (Babel42).
  * Reddit is the most-cited domain overall (Contently, Apr 2026).
  * AI Overviews and AI Mode share only 13.7% of cited URLs (Ahrefs, Dec 2025).
  * Perplexity weights recency (AISEOShift, 2026).
  * Sources: https://www.seo-day.de/news/article/the-50-most-cited-websites-in-google-ai-mode-july-2026?lang=en, https://babel42.io/research/ai-assistants-citations-2026, https://contently.com/2026/04/29/top-sources-llms-cite/, https://aiseoshift.com/blog/ai-citation-study-what-gets-cited-2026/

**llms.txt**
* Ahrefs, 137,210 domains: 97% of llms.txt files got zero requests in May 2026; the readers that do fetch it are mainly coding agents. [vendor] https://ahrefs.com/blog/llmstxt-study/ (2026)
* Google's AI optimization guide lists llms.txt among things you do not need (per the October brief).
* Blogger cannot serve a file at `/llms.txt`.
* **Verdict: skip** (unchanged).

---

## 3. Prioritized actions

Order = expected effect on being found and cited, divided by effort. Each item has its spec and source.

### 1. [Owner] Turn on Bing: import the site, then add the API key, so the existing workflow starts submitting
* **Why now:**
  * The workflow has run daily and "succeeded" while doing nothing: the 2026-12-04 log says the key is not set.
  * Bing feeds Copilot and Bing AI answers, and it is ChatGPT search's most-documented index. Being absent from Bing caps three of the six target engines.
  * A `site:` query from here returned no blog pages (weak evidence; datacenter results vary).
* **Spec:** follow `daily/search-console-bing.md` section 2 as written:
  1. bing.com/webmasters → Import from Google Search Console → acts39.blogspot.com.
  2. Settings → API access → API key → GitHub secret `BING_WEBMASTER_API_KEY`.
  3. Actions → "Bing URL submission" → mode `all`, once.
* **Add:** in Bing → Sitemaps, also submit the RSS feed `https://acts39.blogspot.com/feeds/posts/default?alt=rss`. Bing accepts RSS/Atom as sitemaps, and the feed carries the newest posts.
* **Afterwards:** check the AI Performance report (Citations, Grounding queries, Intents) monthly.
* **Session part, DONE:** the workflow uses the JSON endpoint, which survives the 2026-08-31 SOAP/POX retirement. IndexNow stays impossible on blogspot: the key must be a `.txt` file at the root, and a key file's folder limits which URLs it covers [IndexNow, read 12-05] https://www.indexnow.org/documentation.

### 2. [Owner] Remove the "Ubuntu"/"Blogger" entity conflict from every page
* **Problem:**
  * Blogger's theme emits BlogPosting JSON-LD with author **"Ubuntu"** (the Blogger profile's display name) and publisher **"Blogger"** on every post and six times on the home page.
  * Our in-body Article says author **Prof. H**, publisher **Verdict Picks**.
  * Every post links to the YouTube channel `@ubuntu29`.
  * Bing asks for "clear and consistent entity names". Google's October text treats deceptive authorship as a low-quality signal, and two conflicting authors on one page is the cheapest thing to remove.
* **Spec:**
  1. **Blogger profile display name → `Prof. H`.** Do this in blogger.com → Settings → User profile (or the profile https://www.blogger.com/profile/00790817791661541818 → Edit profile) → Display name. Takes 2 minutes and fixes `author.name` on every page at once. The menu path may differ slightly.
  2. **Theme publisher:** Theme → ⋮ → Edit HTML → search `postMetadataJSONPublisher`. Inside it, replace `"name": "Blogger"` with `"name": "Verdict Picks"`, and the logo `url` with a hosted Verdict Picks logo of at most 600×60. A Session can export one to GitHub Pages from `brand/logo/`. Back up the theme first (Theme → ⋮ → Backup).
  3. **YouTube:** rename the channel's display name to "Verdict Picks" (or "Prof. H · Verdict Picks"). Change the `@ubuntu29` handle only if the old one redirects. YouTube is the most-cited domain in AI Mode [vendor], so its name should match the blog's.
* **Source:** [Bing] guidelines via SEJ (2026); [Google] creating-helpful-content, read 12-05.

### 3. [Owner + Session] A real human fact-check on every post, recorded and shown only when true
* **Why:**
  * Google now says it is "critical to manually factcheck and review all AI-generated content … before publishing" (Oct 2026).
  * Bing may drop "large-scale content generated without oversight … or editorial review".
  * The August and September 2026 spam updates hit programmatic Amazon affiliate sites [3rd].
  * The blog publishes daily drafts written by sessions, and the "deceptive authorship" text names "false credentials".
* **[Owner] spec:**
  * Before or within 24 h of publishing, Prof. H reads the post, checks its 3–5 load-bearing numbers against the linked sources, and adds a line to `daily/improve-log.md`: `* YYYY-MM-DD · <key> · fact-checked by Prof. H`.
  * Keep the About page's credential claims ("former Samsung researcher", "dozens of textbooks") verifiable from https://profhlab.com/about/.
  * Decide whether "Prof. H" is explained there as a pen name of a named real person. A pen name tied to a verifiable person is not a "made-up name"; an unverifiable one is closer to it.
* **[Session] spec:** in `scripts/seo_layer.py` (byline step), add `· Fact-checked by Prof. H on <Month D, YYYY>` after the Updated date **only** when the improve log has that entry for the post key. Then set `reviewedBy` in the Article JSON-LD to `author.PERSON` and `lastReviewed` to the ISO date. Never print the line without the log entry.

### 4. [Owner] One theme edit: image preview, social card, site name, archive noindex
* **Theme → Edit HTML**, immediately after `<head>`, paste:
  ```html
  <meta content='max-image-preview:large' name='robots'/>
  <meta content='summary_large_image' name='twitter:card'/>
  <b:if cond='data:view.isHomepage'>
  <script type='application/ld+json'>{"@context":"https://schema.org","@type":"WebSite","name":"Verdict Picks","alternateName":["VerdictPicks","acts39.blogspot.com"],"url":"https://acts39.blogspot.com/"}</script>
  </b:if>
  ```
  * `max-image-preview:large` is required for large Discover cards; our covers are already 1200 px wide and hosted. [Google] https://developers.google.com/search/docs/appearance/google-discover (undated).
  * WebSite schema on the home page is how Google picks the site name for domain- and subdomain-level sites. Today the only home-page schema says "Blogger". [Google] https://developers.google.com/search/docs/appearance/site-names (undated).
* **Settings → Crawlers and indexing → Enable custom robots header tags:**
  * Home page: `all`.
  * Archive and search pages: `noindex`.
  * Posts and pages: `all`.
  * Never `nosnippet`, `noarchive` or `max-snippet`.
  * Live check: `/2026/11/` and label pages have no noindex today. PENDING since October.
* **Verify:** View Source on a post and find each line once. Rich Results Test on the home page shows "WebSite".

### 5. [Owner] Search Console: confirm AI inclusion, annotate the updates, read the AI report
* **Spec:**
  * Settings → **Search generative AI features**: make sure the site is **included**, not opted out. This is required for Favorites to show in AI Mode and AI Overviews, and for any AI citation at all.
  * Performance → add custom annotations: "Nov core 11-10→11-24" and the December core update's start date once Google announces it. https://support.google.com/webmasters/answer/16530728
  * Monthly: the Generative AI performance tab (impressions by page) next to Bing's AI Performance. Copy both into `daily/traffic-log.md` so a Session can read the numbers.
* **Do not judge the December update** until a week after it completes. [Google] https://developers.google.com/search/docs/appearance/core-updates

### 6. [Session] "Add Verdict Picks to your Google favorites" on every post and on the Follow page
* **Why:** new on 2026-12-01. A reader who favorites the site sees it more often in Top Stories and, as a badged supporting link, in AI Mode and AI Overviews. Subdomain-level sites are eligible.
* **Spec:**
  * Use the plain deeplink. It needs no script, survives Blogger's editor and adds no JavaScript to a 335 KB page.
  * Place one line in the post footer, next to the existing RSS/YouTube follow buttons, in `scripts/assemble_post.py` (where the footer's "RSS feed" button is generated), and on `brand/pages/follow.html`:
  ```html
  <a href="https://www.google.com/preferences/favorites?q=acts39.blogspot.com" rel="noopener" target="_blank" style="display:inline-block;text-decoration:none;font-weight:700;font-size:15px;padding:10px 16px;border-radius:9px;background:#fff;color:#1B2A41;border:2px solid #1B2A41;">Add Verdict Picks to your Google favorites</a>
  ```
* **Wording rules:**
  * The text must contain "favorites", never "Preferred sources" (Google asks custom buttons to switch to "Add to favorites" wording).
  * Do not use Google's "G" logo on a custom button.
  * Social posts may say: "Add us to your Google favorites: <link>".
* **Check once** in a signed-in browser [Owner, 1 minute] that the link opens the Favorites sheet for acts39.blogspot.com and does not reject a blogspot subdomain. Trade press reported duplicate entries at launch.
* **Source:** [Google, read 12-05] https://developers.google.com/search/docs/appearance/favorites
* **If a custom domain comes later:** change `q=` to the new domain.

### 7. [Session] Answer-first passages and four query-type templates (see section 4 for the full rules)
* **Already DONE:** question-form H2 + one bold verdict sentence (`seo_layer.py` step 4), Key takeaways box, a real `<table>`, FAQ + FAQPage, Sources sections (43 of 48 posts), dated non-Amazon prices.
* **New:**
  1. Under every question H2, the first paragraph is a **standalone 40–60-word answer** that contains the number, its unit, its source and its date, and no links. Links follow in the next paragraph.
  2. Every guide carries at least one **computed number nobody else states in that form**: cost per year, cost per use, measured-versus-claimed, or years to break even. Show the formula and dated inputs.
  3. Use the **exact model names and numbers** of every product, identically in H2s, the table, alt text and JSON-LD.
  4. Add a one-line **"What changed in this update"** under the byline when `updated` differs from the published date.
* **Implement in** `daily/template-00-easy.html` and the checks in `scripts/check_post.py`. Fail a post whose question H2 is followed by a first paragraph over 70 words or with no digit.
* **Sources:**
  * [Google] reviews guidance (measurable results, alternatives, changes from earlier versions).
  * [Google] December core update focus on "longer and more complex questions".
  * [Bing] facts stated directly, essential information near the top, consistent entity names.
  * [Microsoft Ads] tables, FAQ and freshness (Oct 2025, in the October brief).
  * [vendor] 30–50-word capsule answers under question headings (AEO Content 2026, weak evidence).

### 8. [Session] Structured data that names entities: pros and cons on single-product reviews, Organization + Person on the About page
* **(a) Pros and cons** for posts that review one product (Owala FreeSip, AirTag 2, Bissell Little Green, NOCO GB40, Levoit Core 300P, Bedsure throw, O-Cedar, Beckham pillows):
  * Add to `seo_layer.py` behind a new config key `"review_of": "<card id>"`.
  * The page must show the same statements as visible "What we like" / "What could be better" lists.
  ```json
  {"@context":"https://schema.org","@type":"Product","name":"Owala FreeSip (24 oz)","brand":{"@type":"Brand","name":"Owala"},
   "review":{"@type":"Review","author":{"@type":"Person","name":"Prof. H","url":"https://acts39.blogspot.com/p/about-verdict-picks.html#prof-h"},
    "positiveNotes":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":1,"name":"…"},{"@type":"ListItem","position":2,"name":"…"}]},
    "negativeNotes":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":1,"name":"…"}]}}}
  ```
  * **Rules:**
    * At least two statements in total.
    * Only editorial review pages are eligible, never roundups (product rich results need a page about one product).
    * No `reviewRating` unless the post shows our own score; never a number from Amazon (`daily/README.md` Amazon data rules).
    * No `offers` with Amazon prices.
  * [Google, read 12-05] https://developers.google.com/search/docs/appearance/structured-data/product-snippet
* **(b) About page** (`brand/pages/about.html`, published through `publish_blogger.py`): one minified JSON-LD block.
  ```json
  [{"@context":"https://schema.org","@type":"Organization","@id":"https://acts39.blogspot.com/#org","name":"Verdict Picks","url":"https://acts39.blogspot.com/","logo":"<hosted logo URL>","sameAs":["<YouTube channel URL>","<Pinterest profile URL>"]},
   {"@context":"https://schema.org","@type":"Person","@id":"https://acts39.blogspot.com/p/about-verdict-picks.html#prof-h","name":"Prof. H","jobTitle":"Professor of AI and robotics","url":"https://acts39.blogspot.com/p/about-verdict-picks.html#prof-h","sameAs":["https://profhlab.com/about/"],"worksFor":{"@id":"https://acts39.blogspot.com/#org"}}]
  ```
  * Google accepts Organization markup on the home page or on "a single page that describes your organization", such as About. [Google] https://developers.google.com/search/docs/appearance/structured-data/organization (undated)
* **(c) Article block in `seo_layer.py`:**
  * Add `"@id": url + "#article"` and `"description"` (the post's search description from `daily/search-descriptions.md`).
  * Add `"about"`: a list of `{"@type":"Product","name":<exact model name>,"brand":{"@type":"Brand","name":…}}` from `cards.json`.
  * Set `publisher` to `{"@id":"https://acts39.blogspot.com/#org"}` plus name.
  * Use `author.PERSON` with the same `@id` as the About page.
  * No rich result follows from this; it is entity clarity for Bing and LLM parsers, at near-zero cost.

### 9. [Session] Stop re-publishing unchanged pages and posts (honest `lastmod` and `dateModified`)
* **Problem:**
  * `publish_blogger.py` PUTs every hub and tool page on each `--hubs-only` run, so `sitemap-pages.xml` shows today's `lastmod` for 8 pages daily.
  * A full run PATCHes every post, which moves Blogger's `dateModified` without a content change.
  * Google uses `lastmod` only if it is "consistently and verifiably accurate". [Google] https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap (undated)
* **Spec:**
  * Before each PUT/PATCH, GET the page or post with `fetchBodies=true`.
  * Compare a normalized body (strip whitespace runs and the `zx=` cache tokens) with the local content, and skip when equal. Print `unchanged: <title>`.
  * `price_check.py` output only counts as a change when a price or date in it changed.

### 10. [Owner, or Claude in Chrome] Clear the search-description backlog
* Most posts lack a search description. Only the first seven were entered by hand (September brief), and 4 of the 5 recent posts sampled on 12-05 had no `<meta name="description">`. Their share cards and Bing snippets use the blog-wide sentence.
* Texts are ready in `daily/search-descriptions.md`. The Chrome prompt is at the top of that file.
* PENDING since September; the API cannot set this field.

### 11. [Owner, optional] Custom robots.txt that lists both sitemaps and explicitly allows Google-Extended
* **Why:**
  * The default robots.txt does not list `sitemap-pages.xml` (hubs, About, How We Rank), so Bing, Perplexity and others must find those pages through links.
  * Google says sites that "specifically allow Google-Extended" are eligible for Gemini Apps grounding (Oct 30, 2026). The default `User-agent: *` probably counts, but an explicit line removes the doubt.
* **Risk:** a custom robots.txt replaces Blogger's default, and one typo can de-index the blog. Paste exactly this, then open `/robots.txt` and run Search Console's robots.txt report the same day:
  ```text
  User-agent: Mediapartners-Google
  Disallow:

  User-agent: Google-Extended
  Allow: /

  User-agent: *
  Disallow: /search
  Disallow: /share-widget
  Allow: /

  Sitemap: https://acts39.blogspot.com/sitemap.xml
  Sitemap: https://acts39.blogspot.com/sitemap-pages.xml
  ```
* Never add a `User-agent: OAI-SearchBot` / `PerplexityBot` / `bingbot` group with a Disallow. Leave AIPREF policy tokens out until Google supports them (2027), because opting out of training there is read as disallowing Google-Extended.

### 12. [Owner] Custom domain (unchanged from October, still the biggest structural upgrade)
* Enables IndexNow (root key file through a host that serves files, e.g. Cloudflare), a Domain property, and a brand entity that is not "blogspot".
* Do it before Favorites, Search profile and backlinks accumulate on `acts39.blogspot.com`. Blogger redirects the old address, but Favorites and the `q=` deeplink are tied to the site entered.

### 13. [Session] Video: keep the Shorts and their links, add nothing heavier
* **DONE:**
  * Shorts are embedded with VideoObject JSON-LD (`publish_blogger.py`).
  * Every YouTube description starts with the post URL and cites the primary sources (`posts/*/youtube.json`).
* **Add:** in `youtube.json` descriptions, a final line "Written and fact-checked by Prof. H, Verdict Picks", once action 3 is in place, so the channel, the blog and the author share one entity.
* YouTube's share of AI citations [vendor] makes the channel worth keeping current. Google shows video results mainly when video is the page's main content, so do not expect video rich results for long guides.

### 14. [Owner, later] Google Search profile
* US-only. Reportedly needs 10,000 followers on YouTube/Instagram/X/TikTok (Sep 2026, unconfirmed).
* Once eligible: claim at profile.google.com, then a Session adds the text link `<a href="https://profile.google.com/@<handle>">Find us on Google Search</a>` to the About and Follow pages.
* [Google] https://developers.google.com/search/docs/appearance/search-profiles

### 15. [Session/Owner, low] Small consistency fixes
* **Titles:** 34 of 48 live titles are over 75 characters (median 83), against the September 60–75 rule. Keep the decisive number in the first 60 characters on new posts. Do not retitle live posts just for length, because that changes the slug title and alias handling.
* **Post title as H1 [Owner, theme]:** optional. In the Blog widget's post template, change `<h3 class='post-title entry-title'>` to `<h1 …>` on item pages and keep the blog name as a non-heading on item pages. Low value; Google does not require a single H1.

---

## 4. Content rules for the four query types (for `daily/template-00-easy.html`, `scripts/seo_layer.py` configs and `scripts/check_post.py`)

Every rule keeps the Amazon data rules in `daily/README.md`: no Amazon prices, ratings or review quotes.

**Common to all four**
1. **Title and H1 text:** the question's own words plus the decisive number, e.g. "Is the Ninja CREAMi Worth It? $X per Pint After 40 Pints".
2. **First 100 words:** a verdict, who it is for and who should skip, one number with its source and date, and what we did and did not do ("we did not test these" stays).
3. **Question H2s phrased as people search them.** Under each, a 40–60-word standalone answer (number + unit + source + date, no links), then detail.
4. **One comparison `<table>`** with `<th>` headers and identical rows for every product, with exact model names.
5. **Sources section** with dated links to primary sources: the maker's manual, lab tests, government data (EIA, EPA, CPSC) and studies.
6. **Freshness:**
   * Change "Updated" and `dateModified` only on a real change, and say what changed in one line.
   * Re-check prices and recalls monthly on the top 10 posts by Search Console impressions.
   * Perplexity weights recency [vendor]; Google wants honest dates.

**"Is X worth it?"**
* First sentence: "Yes for <who>, no for <who>", plus the deciding number.
* Required sections:
  * "What you pay over N years" (price + consumables + electricity, each input dated);
  * "What it replaces" (the cheaper way to get the same result, with its cost);
  * "Who should skip it";
  * "Cheaper alternative that is good enough".
* Schema: none beyond the existing Article/FAQ; pros and cons (action 8a) when the page reviews one product.

**"X vs Y"**
* One table, with columns = products and rows = price band, key spec, measured value (with source), consumable cost, warranty, cost per year, "pick it if".
* Then two paired sentences: "Pick X if …" / "Pick Y if …".
* Name generation and model-number traps (Google asks how a product improved on earlier versions).
* Keep each "vs" pair on its own URL (Bing: one topic per URL). Link the pair from the category hub.

**"Cost per year"**
* Show the formula in words and numbers: `(purchase price ÷ expected years) + consumables per year + kWh × hours × days × $/kWh`.
* Give each input's source and date: EIA average residential price for the month used, the maker's watt rating, filter or pod prices at non-Amazon stores.
* A three-row table: light, typical and heavy use.
* A one-line answer at the top: "About $N a year for typical use (our math, inputs dated <date>)".
* This number is "original information" (Google's originality attribute) that roundups lack.

**"How long does X last?"**
* Open with a range in years and what sets it: warranty length, the maker's stated life, battery cycle ratings, owner reports from non-Amazon retailers and forums with dates.
* Then three sections:
  * "What fails first" (failure modes and part costs);
  * "Signs it's time to replace";
  * "How to make it last longer" (maintenance steps from the manual).
* Add the cost-per-year link-back (lifespan feeds the cost math).

---

## 5. Already done (do not redo)

Covered in the September and October briefs and confirmed in the repo or on the live site on 2026-12-05.
* Question H2s with a verdict sentence, Key takeaways, Korean summary, real tables.
* Minified JSON-LD in posts: Article with Person author Prof. H (`scripts/author.py`), ItemList and FAQPage.
* Published/Updated byline linking to the About page, with Vera disclosed as an illustrated persona.
* `nofollow sponsored` on Amazon links.
* Hosted 1200×630 cover used as `og:image`.
* Sources sections and dated non-Amazon prices from several retailers.
* Search Console sitemaps submitted.
* Blogger default robots.txt allowing all AI crawlers (tested 12-05).
* Bing workflow built on the JSON API.
* VideoObject on Shorts; YouTube descriptions linking to posts.
* Not done on purpose: llms.txt (skip), IndexNow on blogspot (impossible), FAQ rich results (ended May 2026; FAQPage kept for Bing).

## 6. Not worth doing now
* **llms.txt:** see section 2.
* **Google Indexing API:** jobs and livestream pages only.
* **AIPREF training tokens:** not supported before 2027, and an opt-out would also drop Gemini grounding.
* **Review stars from any Amazon data:** forbidden.
* **ItemList carousel tweaks:** carousels need separate URLs per item.
* **Chasing site reputation abuse rules:** not applicable.
* **Rewriting pages into Markdown or "AI-only" chunks:** Google's AI optimization guide says this is not needed.
