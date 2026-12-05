# 03 — Amazon Associates and FTC affiliate-compliance audit (2026-12-05)

Reviewer role: Amazon Associates and FTC affiliate-compliance auditor. I edited only this file. I did not publish, post, comment, call the YouTube or Blogger APIs, or commit, and I opened no amazon.com product pages.

## Sources read on 2026-12-05 (official pages)

| Document | URL | Version shown |
|---|---|---|
| Amazon Associates Program Operating Agreement | https://affiliate-program.amazon.com/help/operating/agreement | "Updated: October 15, 2025" |
| Associates Program Policies (this page also contains the **Trademark Guidelines**, the Products Statement and the IP License; `/help/operating/trademarks` only loads a JS shell) | https://affiliate-program.amazon.com/help/operating/policies | "Updated: April 14, 2026" |
| "What's changed" (April 14, 2026) | https://affiliate-program.amazon.com/help/operating/compare | paid or boosted ads that link to Amazon now disqualify purchases; new definition of original content |
| FTC, "FTC's Endorsement Guides: What People Are Asking" | https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking | no date on the page; it says the Guides were "revised in 2023" |
| 16 CFR 255.5 (material connections), Example 11 (affiliate blogger) | https://www.law.cornell.edu/cfr/text/16/255.5 (eCFR blocked automated access) | current CFR text |
| Google AdSense, required privacy-policy content | https://support.google.com/adsense/answer/1348695 | ©2026 |

Clauses I rely on (quoted from the pages above):
* **Policies, Participation Req. §2 (prices):** "your Site may only show prices and availability if: (a) we serve the link … or (b) you obtain Product pricing and availability data via Creators API or PA API". Next paragraph: "if you choose to display prices for any Product on your Site in any 'comparison' format … together with prices for the same or similar products offered through any web site … other than an Amazon Site, you must display both the lowest 'new' price and, if we provide it to you, the lowest 'used' price at which the Product is available on the Amazon Site."
* **§2, accuracy:** "You must not make inaccurate, overbroad, deceptive or otherwise misleading claims about any Product, an Amazon Site, or any of our policies, promotions, or prices." **§2, promotions:** "You must remove … references to limited time promotions as soon as that promotion … ends."
* **§6(t):** "You will not display or otherwise use any of our customer reviews or star ratings, in part or in whole, on your Site unless you have obtained a link to that customer review or star rating through Creators API or PA API".
* **§6(y):** "Unless otherwise agreed by Amazon, your Site must not have price tracking and/or price alerting functionality." **§6(w):** links must not be unclear about going to Amazon.
* **§4 (promotional limits):** Special Links are allowed in emails and DMs that the recipient opted into, and you are the CAN-SPAM "Sender". **Trademark Guidelines 3(iv):** Amazon Marks may not be used "in offline material or email".
* **Operating Agreement §5:** "You must clearly and prominently state … 'As an Amazon Associate I earn from qualifying purchases.'"
* **FTC FAQ:** "The closer the disclosure is to your recommendation, the better"; "'Paid link' right next to an affiliate link should be an adequate disclosure"; "consumers might not understand that 'affiliate link' means … getting paid"; for video, "disclose … both in the videos and in the description near the links", because "consumers can easily miss disclosures in the video description". **16 CFR 255.5 Ex. 11:** a blogger with affiliate links must clearly and conspicuously disclose the commission.

---

## Findings, ranked

| # | Severity | Finding | Where |
|---|---|---|---|
| 1 | **BLOCKER** | An Amazon review count is live on the bidet guide: "84,000+ ratings" | posts/2026-10-best-bidet-2026/post.html:330, cards.json:86 |
| 2 | **BLOCKER if applied** | Owner text D says "Tested by Data" and promises price lines "across Amazon, Target, …" | OWNER-PROPOSALS.md D |
| 3 | MAJOR (top) | 18 posts have "Where to buy" price comparison charts with an Amazon row and no Amazon price, and the generator keeps making them | scripts/daily_infographic.py:47-58 and 18 posts |
| 4 | MAJOR | Expired "this week" sale prices still sit next to Amazon buttons, and one post still refers to Amazon's own Black Friday sale | best-robot-vacuums, best-smart-glasses, black-friday-2026-best-sellers:530 |
| 5 | MAJOR | Verdict box: store prices sit directly above "See today's price on Amazon", with no "(paid link)" and the disclosure placed after the button | scripts/verdict_box.py:25-31 |
| 6 | MAJOR | Price Check page plus the email's "Price lines that moved / now buy" read as price tracking and price alerting (§6(y)), and the page claims the button "opens the product" when 94 of 131 links are search pages | brand/pages/price-check.html:33; build_digest.py:42-47 |
| 7 | MAJOR | The privacy policy says "We do not collect email addresses" while the email digest is being launched | brand/pages/privacy-policy.html:25 |
| 8 | MAJOR | Site-wide claim that "the buttons show today's price", and "why Amazon usually wins", are inaccurate claims about Amazon prices | how-we-rank.html:9, about.html:47, chart footers, beckham chart |
| 9 | MINOR | YouTube: the disclosure is at the bottom of both descriptions, with none in the video; the comment and end-card copy promise "today's prices" | season2-youtube.json, channel About, youtube_comment.py:33, toon_shorts.py:127 |
| 10 | MINOR | Reddit drafts: the disclosure is at the end and uses the words "affiliate links" | daily/reddit-drafts-2026-12.md:32, :50 |
| 11 | MINOR | Digest: the docstring misstates Amazon's rule; all "The guide" links go to Price Check; the preheader is cut mid-word; the CAN-SPAM footer comes from Kit | scripts/build_digest.py:11-12, :44 |
| 12 | MINOR | Two Amazon search links lose the "+" in the model name (Q10 S5+, Q7 M5+) | 10 links |
| 13 | MINOR | "Free with Prime" in 13 charts states an Amazon policy as a blanket fact | see §1.4 |

---

## 1. Amazon links in posts/*/post.html

### 1.1 rel="nofollow sponsored": zero misses
I parsed every `<a>` in the 48 `posts/*/post.html` and in the 48 live pages (fetched today from the URLs in scripts/publish_blogger.py).

* Repo: **663 Amazon Special Links, 663 with `rel="nofollow sponsored noopener"`, 0 misses.** 663 carry `tag=verdictpicks-20`. 506 are search links (`/s?k=`), 155 are `/dp/` links and 2 are `/tryprimefree` bounty links.
* Live: 663 Amazon links on the 48 live posts, 0 misses and 0 untagged links. The live HTML matches the repo.
* The one other amazon-domain link, `https://www.aboutamazon.com/news/retail/how-amazon-offers-genuine-deals-to-customers` (posts/2026-11-how-to-tell-if-a-black-friday-deal-is-real/post.html:159), is an editorial source with no tag and `rel="noopener"`. That is correct: it is not a paid link, so it should not be marked sponsored.
* Misses per post: **0 in every post.** The per-post counts range from 3 (instant-pot-duo-6-quart) to 47 (best-wireless-earbuds). The script is in my scratchpad and can be rerun.
* On every live post, the Associates statement comes before the first Amazon link (byline line, for example posts/2026-11-robot-vacuums-without-a-camera/post.html:52), and per-button "(paid link)" labels are present (19 on that post). This meets Operating Agreement §5 and the FTC "near the link" guidance.

### 1.2 Amazon images: none
No `img`, `srcset`, `poster` or SVG `<image>` in any post or live page loads from an Amazon host (m.media-amazon, images-amazon, ssl-images-amazon). Product images are maker press-kit photos credited in the cards (for example luxe-bidet-neo-120.jpg, "LUXE Bidet press kit"). There are no Amazon logos. The word "Amazon" appears in charts as plain text only.

### 1.3 Amazon prices, ratings and review counts
* **Prices:** I found no Amazon product price stated as a number. Every price I sampled names a non-Amazon store or a list price and carries a date. The Alexa+ ($19.99/mo) and Kindle+ ($11.99/mo) figures are Amazon *service* fees from Amazon's own help and news pages, dated (smart-speakers, kindle posts). That is acceptable, because they are not Product offer prices.
* **Ratings and counts:** every rating I sampled names Walmart, Target, Best Buy, Home Depot, a maker store or a reviewer, with a date. **One exception:**

**BLOCKER 1. The bidet guide shows Amazon's review count.**
`posts/2026-10-best-bidet-2026/post.html:330` (also `post.src.html:285` and `cards.json:86`, `"chip": "1 nozzle · 84,000+ ratings"`) prints **"1 nozzle · 84,000+ ratings"** on the LUXE NEO 120 card. It is live on https://acts39.blogspot.com/2026/10/best-bidet-2026.html. Our own research shows where the number came from: `research/bidets-2026-10-supplement.md:115` records "84,356 global ratings" from an amazon.com product-reviews URL for ASIN B07Q4RCLL1, and `research/bidets-2026-10.md:30` gives "4.6 / 84,093 (best-seller list)". This is Amazon customer-review data "in part" (Policies §6(t)) and breaks the brief's hard rule. The same page says at line 96, "(Amazon's rules for affiliates keep its own star ratings off pages like this one.)"
*Fix:* in cards.json set `"chip": "1 nozzle · rear wash only"`, rebuild (or edit post.html:330 and post.src.html:285 the same way), and republish the bidet post. Then make `check_post.py` catch this kind of count: today its patterns only fire when the word "Amazon" is next to the count (check_post.py:17-19). Add:
```python
# a rating/review count must name a non-Amazon source in the same element
("unattributed rating or review count (Amazon data?)",
 r">[^<]{0,60}\b\d[\d,.]*\+?\s*(?:global\s+)?(?:ratings?|reviews?)\b(?![^<]{0,80}(?:Walmart|Target|Best Buy|Home Depot|Lowe|Costco|Chewy|Wayfair|store|site))[^<]{0,40}<"),
```
Also add "never copy counts from research notes that cite amazon.com" to daily/README.md:9. The research files contain Amazon review counts and prices taken from snippets (bidets-2026-10.md:30, :54), and that is how this one leaked.

### 1.4 Related issue in the posts: "Where to buy" price comparison charts with an Amazon row (MAJOR 3)
`scripts/daily_infographic.py:47-58` (`stores()`) draws a chart with the columns Store | **Price seen** | Delivery | Returns | Note. In 18 posts it includes an **Amazon row that says "See today's price (button)" / "See the button"** between Target, Walmart, Kohl's, Costco and others, each with a dollar price:

levoit-core-300p:171, noco-boost-plus-gb40:170, beckham-pillows:175, bedsure-heated-throw:141, dreo-space-heater:171, furhaven-dog-bed:191, instant-pot-duo-6-quart:166, instant-pot-duo-vs-duo-plus-vs-rio:329, meat-thermometer:301, o-cedar-spin-mop:160, redtiger-f7np:164, rubbermaid-brilliance:181, heated-blanket-recalls:169, kitchenaid-classic-vs-artisan:369, ninja-creami:379, hand-warmer-recalls:286, humidifier:447, sad-lamp:410 (all `posts/<dir>/post.html:<line>`).

This is a price table for the same product at several sites, with Amazon placed in it as one of the compared stores but without the "lowest new price" that §2 requires when you display prices "in any 'comparison' format". One can argue that the clause only applies once you show an Amazon price. But the Amazon row with its price left out is exactly the comparison layout the clause describes, and the account is still in its 180-day review (daily/README.md:9). Two charts make it worse:
* the beckham chart title reads **"Where to buy it, and why Amazon usually wins"** (post.html:175-176), a claim about Amazon's price that we never show (§2, "misleading claims about … prices").
* the noco chart reads "when Amazon is not the best bet" (post.html:170).
* "Free with Prime" (13 charts) states an Amazon shipping policy as a blanket fact, which is not true for every item or seller.

*Fix (generator; do this before the next post):* in `scripts/daily_infographic.py`, `stores()` never draws an Amazon row, and its title must not be a price comparison:
```python
def stores(spec):
    rows = [r for r in spec["rows"] if not r["store"].lower().startswith("amazon")]   # Amazon: the button only, never a row in a price table
    ...
```
In each of the 18 posts' infographic specs, delete the Amazon row. Rename "Where to buy it, and why Amazon usually wins" to "Other stores we checked" and "…when Amazon is not the best bet" to "Other stores we checked". Change the footer "The buttons show today's price." to "Amazon's price appears when you click the button." The safest option, and the one I recommend while the account is under review, is to also drop the "Price seen" column from these charts. Keep the dated store prices in the prose and the Price Check entry, and keep Delivery/Returns/Note in the chart. When Creators API/PA API access exists, an Amazon row may come back with the API's lowest new (and used) price, timestamp and "details" disclaimer.

---

## 2. The new 3-second verdict box (brand/verdict-boxes.json, scripts/verdict_box.py)

What it does now (scripts/verdict_box.py:25-31; live on 8 posts):
* The header reads "Prices checked <date>". The first line is the "Price line" with non-Amazon prices. In 6 of 8 entries two or three stores are compared, for example "$145.60 at Walmart and $169.99 at Carex" (sad lamp) and "$199.99 at Target, Best Buy and Walmart (list $229.99)" (CREAMi).
* Directly under it is an orange button, **"See today's price on Amazon →"**, with `rel="nofollow sponsored noopener"`. The button is correct and clearly labelled as Amazon (§6(w)).
* The disclosure comes **after** the buttons, in 12.5 px grey (#666): "Not sponsored. As an Amazon Associate, Verdict Picks earns from qualifying purchases. Prices change…"
* The Amazon URL is the first card's CTA. I checked all 8, and each matches the top pick (sad lamp DL93011, CREAMi NC301 B08QXB9BH5, KitchenAid K45SS B00004SGFW, Roborock Q10 S5+, HEV320B, eufy E340 B0CD7NT4Y9, Sonos Era 100 SL B0GJ78ZKF6, NOCO GB40 B015TKUPIC).
* There is no Amazon price, rating, count or image. Every line repeats a dated fact from the post. The doorbell "$189.96 / $639.96" comes from post.html:3 and :57, and the SAD lamp "6 of 40" listing audit was of Target, Best Buy and Walmart (post.html:61). That is correct.

**MAJOR 5. Risks and the exact fix.**
1. *Implied Amazon price.* "Walmart $145.60" followed straight away by "See today's price on Amazon →" invites the reader to take the number as Amazon's price, and it puts a multi-store price comparison right next to an Amazon link (same §2 exposure as 1.4).
2. *FTC placement.* The byline disclosure sits one line above the box, which is acceptable. But inside the box the paid nature of the button is disclosed only after it, in small grey text. "Not sponsored" next to an affiliate button can read as "no one pays us".
3. *Search-link accuracy.* 3 of 8 boxes go to search pages (sad lamp, Q10 S5+, HEV320B). The robot box URL is `s?k=Roborock+Q10+S5+`, which Amazon reads as "Roborock Q10 S5", so the search loses the "+" that the box's own model-number trap insists on. The same applies to `Roborock+Q7+M5+` (6 + 4 links in posts and Price Check).

Replace lines 25-31 of scripts/verdict_box.py with:
```python
            f'<span style="font-size:13px;color:#555;font-weight:600;">Store prices checked {esc(c["checked"])} (not Amazon\'s price)</span></div>'
            f'<p style="font-size:18px;line-height:1.5;font-weight:700;margin:0 0 12px;">🏆 Top pick: <span style="color:#1E8E5A;">{esc(c["pick"])}</span>: {esc(c["why"])}</p>'
            f'<ul style="margin:0 0 12px;padding-left:20px;font-size:16px;line-height:1.55;color:#333;">{lis}</ul>'
            f'<p style="font-size:14px;color:#444;margin:0 0 10px;"><strong>Paid link:</strong> as an Amazon Associate, Verdict Picks earns from qualifying purchases. '
            f'The prices above are from the stores named; Amazon shows its own price when you click.</p>'
            f'<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">'
            f'<a href="{html.escape(amazon)}" target="_blank" rel="nofollow sponsored noopener" style="…unchanged…">See today\'s price on Amazon →</a>'
            f'<span style="font-size:13px;color:#555;">(paid link)</span>'
            f'<a href="#{anchor}" style="…unchanged…">Jump to the comparison ↓</a></div>'
            f'<p style="font-size:12.5px;color:#555;margin:12px 0 0;">No brand paid for this pick. Prices change: check the price before you buy.</p></div>{B}\n')
```
In brand/verdict-boxes.json, rename the label "Price line" to **"Price at other stores"** and keep **one** store per line (the cheapest dated one, plus list price if needed), so the box is not a multi-store comparison next to the Amazon button. For example:
* sad lamp: `"$145.60 at Walmart (December 4, 2026)."`
* CREAMi: `"$199.99 at Target (list $229.99), November 30, 2026."`
* KitchenAid: `"$279.99 at Target (November 27, 2026); its low was $199.99 at Lowe's (December 26, 2025)."` (a dated history line from one other store is fine)

In cards.json for robot-vacuums-without-a-camera and the Price Check entries, encode the plus as `k=Roborock+Q10+S5%2B` and `k=Roborock+Q7+M5%2B`. For search links in general, the button text "See today's price on Amazon" is acceptable. "Find the <model> on Amazon" would be more accurate for `/s?k=` links.

---

## 3. YouTube: channel description, Season 2 description, comment script

**Channel description** (live About text read today from youtube.com/channel/UC_U8SBTCVsVrJc-yyBuv4-Q/about; it is not stored in the repo):
* Good: "Not sponsored by any brand. Verdict Picks has Amazon links (as an Amazon Associate it earns from qualifying purchases). Comic art: Google Gemini (AI) from our scripts." There are no Amazon links and no Amazon prices.
* MINOR: the AI disclosure omits the voices. Season 2 states "Google Gemini TTS (AI voices)". Fix: "Comic art and voices: Google Gemini (AI), from our scripts."
* MINOR (risk): "we check independent lab tests (America's Test Kitchen, Consumer Reports)" uses Consumer Reports' name in a promotional bio. CR keeps a No Commercial Use policy against unlicensed promotional use of its name and ratings (I could not open the policy page: it returned 403. Its existence and the 2021 licensing change are reported by retailbrew.com, July 29, 2024, and mouseprint.org, June 3, 2024). Citing CR inside an article is editorial use. A brand tagline is the risky case. Fix: "we read published lab tests, CPSC recall notices and 3-year running costs".
* The disclosure is the second-to-last paragraph, which viewers see only after "more". That is acceptable for a bio, because the bio carries no paid links.

**Season 2** (`shorts/season2-youtube.json`, metadata.en.description and the 10 translations; the video is private and publishes 2026-12-06 15:00 UTC):
* Good: no Amazon links, prices or ratings. "Prices in this video are dated…" is good. The disclosure is present in every language. "Characters and scenes are fictional… Art and voices generated with Google Gemini (AI)" is good. `paid_promotion: false` is correct, because no brand paid. `made_for_kids: false` is correct. The "Ep. 11" sources are labelled "Non-Amazon store prices" (season2.json:376).
* MINOR (FTC): the affiliate disclosure is the last paragraph, after the 12 chapter lines and 7 links, and the video itself has none. The FAQ says a description disclosure is easy to miss and that a disclosure in the video is best. The video recommends specific products ("the Classic is the pick") that the guides then sell through Amazon links. Fix before 2026-12-06 15:00 UTC: make the **second line** of every language's description *"Our guides earn from Amazon links: as an Amazon Associate we earn from qualifying purchases."* For future long-forms and Shorts, add one end-card line to `scripts/toon_shorts.py:127`: *"Verdict Picks earns from Amazon links in its guides."* This should be on screen for at least 2 s and also spoken.

**scripts/youtube_comment.py** (texts at :33-45):
* Good: no Amazon links. Shorts comments send viewers to the channel or a Google search, and long-forms link to the blog. The pinned comments link to our own site, whose pages carry the disclosure, so no disclosure is required in the comment itself.
* MINOR (accuracy): the season template (line 33) says "…plus today's prices". The blog shows dated store prices, not today's prices. Fix: `"📊 Every comparison table, model number and source from this season, with dated store prices:\n"`.
* MINOR: the toon_shorts.py:127 end-card text says "The full review, today's price and the sources are on Verdict Picks". Fix: "The full review, dated prices and the sources are on Verdict Picks."
* The line "Drop the model number below and we'll check its track record" (line 45) is a promise. It is fine only if someone actually answers.

---

## 4. daily/reddit-drafts-2026-12.md

* Good: no Amazon links (correct for Reddit; see §6). The owner is told to read each subreddit's rules. Both drafts disclose that the site is the poster's own. Numbers are sourced and dated. The disposal advice was corrected to match the OCOOPA notice.
* MINOR (FTC wording and placement): the disclosure is the last line, in italics, and says "(it has affiliate links)". The FTC FAQ warns that "affiliate link" alone may not be understood, and placement close to the recommendation is better. Draft 1 recommends the Honeywell HEV320B in its body (line 28) before the disclosure appears.
  *Fix:* make the first line of each body *"Disclosure: I run Verdict Picks, a small review site; I earn a commission on purchases made through its Amazon links."* Change the closing line to *"Full table and every source (my site): <url>"*. Apply to lines 21/32 and 42/50.
* Note: if the owner ever runs Reddit Ads, Promoted Pins or boosted posts, they must link to the blog, never straight to Amazon. Since April 14, 2026, Amazon disqualifies purchases referred "through any paid or boosted advertisement linking to Amazon" (compare page).

---

## 5. scripts/build_digest.py and daily/digest/2026-12-05.html

* Good: there are no Amazon URLs, images, logos or prices, and the build fails on `amazon.`/`amzn.` (build_digest.py:65). This is the safe choice. Policies §4 allows Special Links in *solicited* email, but Trademark Guidelines 3(iv) bar Amazon Marks "in … email", and keeping Amazon out of email removes the question. UTM tags are fine. The footer states "This email has no affiliate links. Our guides do… as an Amazon Associate we earn from qualifying purchases." (digest html:20). That is an accurate FTC disclosure, because the email drives readers to pages with paid links. Naming Amazon in plain text in a required disclosure is acceptable.
* MINOR: the docstring (build_digest.py:11-12) says "Amazon's trademark rules bar its name and links in email contexts we do not control". That is not what the rules say. Fix: `Rules: no Amazon URL, image, logo or price anywhere. Amazon allows paid links only in opted-in email (Program Policies §4) and bars its marks in email (Trademark Guidelines 3(iv)); we keep Amazon out of email entirely and name it only in the disclosure.`
* MAJOR (part of finding 6): the "Price lines that moved" section with "BUY / WAIT" verdicts (html:5-11; code :41-47) turns the weekly email into a price alert for products whose pages carry Amazon buttons. Policies §6(y) bars "price tracking and/or price alerting functionality" on the Site unless Amazon agrees. See §6 below for the fix.
* MAJOR 7: the privacy policy (brand/pages/privacy-policy.html:25) says "We do not collect email addresses unless you write to us." The digest footer says "You're getting this because you signed up at acts39.blogspot.com." Before the Kit form goes live, replace that line with:
  > *Newsletter. If you sign up for our Saturday email, Kit (kit.com) stores your email address and, if you give it, your first name, and tells us whether emails were opened and links clicked. We use it only to send that email. Every email has an unsubscribe link, and you can ask us to delete your address at any time.*
  
  Also update "Last updated". CAN-SPAM: every issue needs a working unsubscribe and a valid physical postal address (a P.O. box is fine). Kit adds both from Settings → Email → address, so confirm one is set. Policies §4 makes us the "Sender".
* MINOR: every "The guide" link points to /p/price-check.html because `guide_url.get(i.get("guide"))` finds no queue URL (html:6-10). The fix is to map Price Check `guide` keys to `scripts/publish_blogger.py` POSTS URLs. The preheader is cut mid-word ("…20% sitew"); cut at a word boundary: `pre = textwrap.shorten(f"{top['name']}: {top['why']}", 110, placeholder="…")`.

---

## 6. The owner's checklist C and texts D

### Checklist C, item by item
| C item | Verdict | Correction |
|---|---|---|
| Associates disclosure on every page near the first link, and site-wide | **Right**, and already done (byline before the first link on every post, footer, "(paid link)" on buttons) | Keep the required sentence word for word: "As an Amazon Associate I earn from qualifying purchases." |
| No Amazon images re-hosted | **Right** (IP License: Program Content only via SiteStripe/API, unaltered); 0 found | — |
| Dated prices, no numbers on buttons, no "% off right now" | **Partly right, but not enough** | Add: never an Amazon price without Creators/PA API; **no multi-store price comparison table with an Amazon row** (§2 comparison clause; finding 3); remove expired sale prices and any reference to an Amazon promotion when it ends (§2; finding 4); never say "the button shows today's price" (finding 8). |
| AdSense: privacy page must mention Google/**DART** cookies | **Wrong / outdated** | Google's current required content (support.google.com/adsense/answer/1348695, read today) does not mention "DART". It requires three statements, and brand/pages/privacy-policy.html:9-13 already has all three plus aboutads.info and EEA consent. **AdSense is on the site:** every live post loads `adsbygoogle.js?client=ca-pub-2877545320607107`. Do not add "DART". |
| Keep ads away from the CTA | **Right** (AdSense placement policy: ads must not be confusable with buttons or navigation) | Keep the 3-second verdict box, card buttons and Price Check rows free of in-article ad slots. |
| Never put Amazon links on Reddit/YouTube | **Safe as a choice, wrong as a rule** | Amazon allows Special Links on a social-media "Site" you list in Associates Central, with the disclosure in the video and the description. Reddit's and subreddits' rules are what make Amazon links there a bad idea. Keep the choice and state the reason correctly. |
| *(missing)* | — | No Amazon star ratings or review counts anywhere, including image text and card chips (finding 1); no price tracking or price-alert features without Amazon's written OK (finding 6); no paid or boosted ads linking straight to Amazon (April 14, 2026 change); no Amazon marks in usernames, board or group names (Policies §1(g)); disclosure inside videos. |

### B (anchor text and buttons), quickly
`rel="nofollow sponsored noopener"` is already on 663/663 links. The proposed button text "Check Current Price on Amazon →" is equivalent to today's "See today's price on Amazon →", and either is fine. Do not rename 663 buttons for it.

### Texts D, statement by statement (compared with the existing brand/pages/*.html)
| Statement in D | Verdict | Exact fix |
|---|---|---|
| Affiliate Disclosure page | The existing brand/pages/affiliate-disclosure.html is already compliant (Amazon Services LLC sentence, required statement, trademark line, no-paid-placement). **Keep the existing page.** | — |
| Privacy: AdSense **DART** cookies | Outdated (see C) | Keep the current §2 text. |
| Privacy: Amazon cookies | The existing text (privacy-policy.html:16) says Amazon attributes "for up to 24 hours". That is incomplete: an item added to the cart within that 24-hour session still credits us if bought within 89 days (Policies, Qualifying Purchases). | "…attribute a purchase to this site if it is made within 24 hours of the click, or within 89 days for items added to the cart in that time." |
| Privacy: YouTube embeds, children | Already present (privacy-policy.html §4, §8) | — |
| Privacy: CCPA/CPRA and GDPR sections | At about 350 views a week the site is below the CCPA "business" thresholds. A full CCPA rights section promises processes that do not exist. GDPR consent for ads is handled by Google's certified CMP (already stated). | Add one line only: "California and EU/UK residents: you can ask us what personal data we hold about you (normally none beyond comments and, if you subscribe, your email) and ask us to delete it: <contact>." Add the newsletter paragraph from §5. |
| About: **"Tested by Data. Distilled into One Clear Verdict."** | **BLOCKER if published.** "Tested" claims testing we do not do. The existing about.html says "We research; we do not lab-test", the brief forbids "tested" claims, and an FTC endorsement must reflect the endorser's actual experience. | "**Checked against the data. Distilled into one clear verdict.**" |
| About: "synthesis of ATK, Consumer Reports, CNET, Yale" | **Overclaims.** In the 48 posts, Yale appears in 1 (SAD lamp), CNET in 5, ATK in 10, and Consumer Reports in 40 (often as cited by others). A tagline built on CR's name is a commercial-use risk (see §3). | Use the existing about.html wording: "independent lab tests from outlets that measure things (RTINGS, Vacuum Wars, Tom's Guide, TechGearLab, Consumer Reports and others)". No outlet logos. |
| About: cross-check against owner reports at Target/Walmart/Best Buy/Costco | Accurate (Target 43 posts, Walmart 46, Best Buy 34, Costco 27) | Add "Home Depot and the makers' own stores" and "never Amazon's reviews". |
| "thousands of verified owner reports" | **Wrong.** We do not verify reviews, and no count supports "thousands" per guide. | "owner reviews at other stores, with the store, the count and the date in each guide". |
| How We Rank 1: lab data audit | Fine if it says "published" | "Published lab data: we read the tests other outlets publish; we do not run our own." |
| How We Rank 2: CPSC + NFPA cross-check | **Overclaims NFPA.** NFPA appears in 3 posts, and the heated-blanket guide says "We found no useful electric-blanket page at Consumer Reports or NFPA… so we cite none of them" (heated-blanket-recalls post.html:166). | "Every pick is checked against CPSC recalls (Recall Check); NFPA or UL guidance is cited where it exists for the category." |
| How We Rank 3: TCO example "$39.99 doorbell + $4.99/month = $219.63" | **The numbers are ours, but the sourcing is missing.** Correcting the brief: the figure *is* in our post, posts/2026-11-video-doorbells-without-a-subscription/post.html:156 (Ring Battery Doorbell 2K, $39.99 at ring.com and Target, Nov 11, 2026, plus 36 × $4.99 Ring Solo monthly = $219.63). The post's headline figure is the annual-billing $189.96, and it is not an Amazon price. | "Example: a Ring Battery Doorbell 2K at $39.99 (ring.com and Target, November 11, 2026) plus Ring's cheapest plan costs $189.96 over 3 years billed yearly, or $219.63 billed monthly ($4.99 × 36). The eufy E340, which needs no plan, was $119.99 (Target, same day)." |
| How We Rank 4: model-number trap audit | Fine | — |
| How We Rank 5: price lines **"across Amazon, Target, Walmart, Best Buy and maker stores"** | **BLOCKER if published.** We never record or show Amazon prices (README:9; Policies §2). | "…across Target, Walmart, Best Buy, Costco, Home Depot and the makers' own stores, each with its date. We never quote Amazon's price; you see it when you click." |
| A: "5-Minute Deal & Price Check **Tool**" | **Risk** under §6(y): "tool" describes price-tracking functionality. | Call it "Price Check (dated price lines)". No alerts, no "price dropped" emails or badges, no history charts. |

### Finding 6 in full: Price Check page (MAJOR)
brand/pages/price-check.html:33 (live at /p/price-check.html, 131 Amazon links): "Is today's price a good one? … tap See today's price, then **compare the price at checkout with our lines**… **The button opens the product on Amazon** with today's price". Three problems:
1. 94 of the 131 links are `/s?k=` search pages, not "the product" (§2 accuracy).
2. A dated, re-checked record of prices ("was $89.99 Oct 26 → $69.99 Dec 5") with Buy/Wait signals, pushed weekly by email as "Price lines that moved", is close to the "price tracking and/or price alerting functionality" that §6(y) bars without Amazon's agreement.
3. Inviting readers to compare Amazon's checkout price with our store-price lines is the §2 comparison layout.

*Fix:*
* Change line 33 to: "Each line is the price we would call a good buy, from prices we saw at other stores and list prices, each dated. The button opens Amazon (a product page or a search for the exact model); Amazon's price appears there."
* Drop "now buy" / "was $X" change language from the email. Make the digest's section "This week's guides and recall checks", and link Price Check as a reference only.
* Ask Associates support in writing (Contact Us) whether a manually curated, dated buy-threshold page with Amazon links is acceptable. Only an answer "in writing by our authorized representative" counts (Operating Agreement, general terms).

### Findings 4 and 8 in full
* **Finding 4, expired sale prices next to Amazon buttons.** posts/2026-09-best-robot-vacuums/post.html has "Top pick this week … $799.99 at Dreame through November 30, 2026" at lines 59, 64, 78, 89, 250, 583 (JSON-LD), 628, 967 and 1039. It is live, and today is December 5. posts/2026-09-best-smart-glasses/post.html:59, 88, 100, 357 have "$284 … through Nov 30" and "$339 at Viture through Nov 30". posts/2026-11-black-friday-2026-best-sellers/post.html:530 has "Amazon runs its own Black Friday sale from November 19 to 30". kindle post:487 says "wait for November 19 to 30".
  *Fix:* replace "this week" with a dated past tense ("Dreame sold it for $799.99 through November 30, 2026"), or update the pick. Make the Amazon-sale sentence past tense or delete it. Add a README rule: any sale price with an end date goes into a list that the daily routine re-checks the day after the end date.
* **Finding 8, "the buttons show today's price."** how-we-rank.html:9 ("the buttons show Amazon's current price"), about.html:47 ("the price on the Amazon button is the one that applies"), the live footer ("the price shown on Amazon at checkout is the one that applies", which is fine), and every chart footer ("The buttons show today's price."). The buttons show no price.
  *Fix:* "Amazon's current price appears when you click a button." about.html:30 ("buying anything on Amazon has become a research project") is acceptable as editorial opinion, not disparagement.

---

## What is good and should stay
* **663 of 663** Amazon links are correctly tagged and carry `nofollow sponsored noopener`, on both repo and live pages. The editorial aboutamazon.com link is correctly left unsponsored.
* The disclosure comes before the first link on every post, in the exact required wording, with "(paid link)" beside the buttons. That is the FTC's own "adequate" example.
* No Amazon images, logos, prices or (with the one bidet exception) ratings anywhere. Ratings are attributed to other stores and dated. The research for this cycle states "no amazon.com pages were opened".
* No false testing claims: posts say "compares documentation… not hands-on tests". Keep the About line "We research; we do not lab-test".
* `check_post.py`'s Amazon-data guard and the README §0 data rules are good and only need the two new patterns (unattributed counts; Amazon row in a price table).
* The email digest keeps Amazon out of email and fails the build on Amazon URLs. Its disclosure footer is accurate.
* The YouTube and Season 2 descriptions carry the Associates disclosure in all 11 languages, plus the AI-art disclosure and "Not sponsored by any brand". They have no Amazon links.
* The Reddit drafts already require disclosure and per-subreddit rule checks.
* The existing Affiliate Disclosure and Privacy pages are better than the proposed replacements. Keep them, with the small edits above.
