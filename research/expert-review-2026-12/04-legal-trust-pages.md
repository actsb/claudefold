# 04: Legal and trust pages (privacy, disclosure, About, How We Rank, Contact)

Reviewer role: privacy and consumer-protection counsel, plus an E-E-A-T editor for US review sites. Date: 2026-12-05.
Scope: `brand/pages/about.html`, `how-we-rank.html`, `privacy-policy.html`, `affiliate-disclosure.html` and `contact.html`, compared with the live pages, with the owner's proposal D (`research/expert-review-2026-12/OWNER-PROPOSALS.md`), and with what the live site actually loads.
This is not legal advice to a client. It is a compliance editor's read of public rules (FTC Act s.5 and Endorsement Guides, CalOPPA, CCPA/CPRA, COPPA, AdSense and Associates program policies). Where a fact could not be checked from here, it is marked **UNVERIFIED (owner check)**.

## 0. Method and evidence

* **Live and repo pages match.** I fetched `/p/about-verdict-picks.html`, `/p/how-we-rank-products.html`, `/p/privacy-cookie-policy.html`, `/p/affiliate-disclosure.html` and `/p/contact-us.html` with curl. After stripping tags, the post body of each is character-for-character the same as the repo file (difflib ratio 1.000 for all five). So every finding below applies to the live site.
* **What the browser loads.** I ran Playwright (headless Chromium, en-US, America/New_York, no EU consent banner shown) on 5 pages on 2026-12-05: the home page, the doorbell post (`/2026/11/video-doorbells-without-subscription.html`), `/p/privacy-cookie-policy.html`, `/p/price-check.html` and a December post URL. For each page I scrolled, waited 14 s, then recorded every request host and every cookie.
* **Usage counts.** I counted source names in all 48 `posts/*/post.html`.

### What actually runs on the live site (2026-12-05)

| Service | Live? | Evidence |
|---|---|---|
| **Google AdSense (Auto ads)** | **YES** | Every page `<head>` loads `pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2877545320607107`. The Blogger config has `'adsenseHasAds': true, 'adsenseAutoAds': true`. Ad iframes load from `googleads.g.doubleclick.net/pagead/ads?client=ca-pub-2877545320607107`. Ad-quality hosts `ep1/ep2.adtrafficquality.google` are called. `https://acts39.blogspot.com/ads.txt` = `google.com, pub-2877545320607107, DIRECT, f08c47fec0942fa0`. (The one ad slot was "unfilled" in my headless run; that is normal for a bot.) |
| Google Analytics / GA4 | **NO** | Blogger config `'analyticsAccountNumber': ''`. There is no `gtag`/`ga`/`dataLayer` on the page and no `googletagmanager.com` request. GA4 is *planned*: `research/readership-growth-2026-12.md:16, :232`. |
| Blogger (Google) | yes | `www.blogger.com` (widgets, comment frame), `resources.blogblog.com`, `themes.googleusercontent.com`, `fonts.gstatic.com` (Google Fonts), `lh3/blogger.googleusercontent.com`. Blogger Stats is built in. |
| **reCAPTCHA** (Blogger comment form) | **YES** | iframe `www.google.com/recaptcha/api2/aframe` and cookie `www.google.com _GRECAPTCHA` on the doorbell post, the privacy page and Price Check. **Not in the current policy.** |
| **YouTube embeds** | **YES** (47 of 48 posts) | `www.youtube.com/embed/...` (not `youtube-nocookie.com`). The cookies **YSC, VISITOR_INFO1_LIVE, __Secure-YNID and __Secure-ROLLOUT_TOKEN on `.youtube.com` are set on page load, without pressing play** (doorbell post). |
| **GitHub Pages images** | **YES** | `actsb.github.io` (13 requests on the doorbell post, 18 on Price Check), `daily/README.md:136-138`. GitHub receives visitors' IP addresses. **Not in the current policy.** |
| Pinterest | link only | "Save to Pinterest" is a plain `<a href="https://pinterest.com/pin/create/button/?url=…">` in all 48 posts. No Pinterest script and no Pinterest request on load. Blogger's share menu (Facebook, X, Pinterest, email) is made of `blogger.com/share-page/…` links. |
| Kit (email) | **NO** | No signup form is live (the only form is Blogger search). The Follow page says "Email: not open yet" (`brand/pages/follow.html`). Kit is planned: `research/readership-growth-2026-12.md:11, :48-56`, `scripts/build_digest.py:3`. |
| EU consent (CMP) | **UNVERIFIED** | Blogger's `#cookieChoiceInfo` notice exists in the CSS but was not shown to my non-EU visit. I could not confirm whether the AdSense "European regulations" message (Google-certified CMP) is published. |
| Amazon | on click only | There is no Amazon script on load. Post links are `rel="nofollow sponsored noopener"`, and "(paid link)" appears 19 times in the doorbell post. |

## 1. Findings (ranked)

### BLOCKER 1: The About page says a human reviews every guide before publication. The production process says otherwise.

* **What the page says.** `brand/pages/about.html:46`: "*AI-assisted, human-checked.* We use AI tools to help draft and check guides, and **Prof. H reviews every guide before it is published**." Line 33 adds: "Verdict Picks is **written and edited by** Prof. H". The byline in every post (`scripts/author.py:12`, `daily/template-00-easy.html:3`) reads "By Prof. H".
* **What the process does.** `daily/README.md:177`: "Routine … cron `53 9 * * *` … a fresh cloud session per run". `daily/routine-prompt.md:11`: "Then publish: `python3 scripts/publish_blogger.py` … `--posts-only --only <key>`". `daily/routine-prompt.md:17`: "Do not ask the owner questions mid-run". The owner gets a Korean report *after* publication (`routine-prompt.md:15`).
* **Why it is a blocker.** A false statement about how reviews are produced is a deceptive claim (FTC Act s.5). It is also the exact "Who/How" signal Google's helpful-content guidance asks publishers to state truthfully. The AI disclosure itself is good. The false part is the pre-publication human review.
* **Fix.** Pick one:
  * (a) The owner actually approves each post before it goes live. The Routine would then stop at "built" and the owner would publish.
  * (b) Make the text true. **Recommended unless the owner wants (a).** The exact text is in §3.3. In short: "Guides are researched and drafted by an AI workflow that Prof. H designed and supervises, under written rules … Prof. H reads every guide after it goes live and corrects it."
* **Byline.** Change "By Prof. H" to "Edited by Prof. H" in `scripts/author.py:12` and `daily/template-00-easy.html:3`. The post template is out of my edit scope; this is flagged for the owner/session.

### BLOCKER 2: "That is the only way this site earns" is false, because AdSense is live.

* **What the page says.** `brand/pages/about.html:53`: "When you buy through the Amazon links … **That is the only way this site earns**".
* **What runs.** AdSense Auto ads are live (see the table in §0).
* **The disclosure page.** `affiliate-disclosure.html` never mentions ads at all.
* **Fix.** Use the texts in §3.1 and §3.3. They say the site earns from (1) Amazon Associates commissions and (2) Google AdSense ads, and that neither one picks the winner.

### MAJOR 1: The site-wide description claims "thousands of Amazon reviews" / "thousands of owner reviews distilled".

* **Where it appears live.** Every page's `<meta name="description">` / `og:description` (including the privacy page) says: "Verdict Picks compares every brand, **distills thousands of Amazon reviews**, and tells you exactly which product to buy…". The blog Description shown on the home page says "every brand compared, **thousands of owner reviews distilled**, one clear verdict."
* **Sources in the repo.** `brand/blogger-setup-guide.md:16, :64`, `brand/brand-kit.md:10`, `brand/seo-configs.json:74, :111`.
* **Why it is wrong.**
  * It contradicts the site's own Amazon-data rule: Amazon reviews "must not shape it either" (`daily/README.md:59`).
  * It is an unsubstantiated volume claim. Several posts say retailer pages blocked our tools and the reviews came from search snippets. For example: "Walmart, Home Depot, Lowe's, Target, REI and Costco pages blocked our tools, so their prices and reviews come from search snippets".
  * No post counts "thousands" of reports.
* **Fix (owner, in Blogger Settings).**
  * Search description (133 characters): `Verdict Picks compares published tests, maker specs and owner reports from US stores, then names one pick for your home and budget.`
  * Blog description: `Buying guides for US shoppers: published tests, recalls, running costs and prices from US stores, each sourced and dated. One clear verdict.`
  * Update the same lines in `brand/blogger-setup-guide.md`, `brand/brand-kit.md` and `brand/seo-configs.json` (owner/session; outside my scope).

### MAJOR 2: The privacy policy does not describe what actually runs, and it misses US-law items.

`brand/pages/privacy-policy.html`, dated October 5, 2026:

* **Missing services.**
  * GitHub Pages image hosting (visitor IP goes to GitHub).
  * reCAPTCHA on the Blogger comment form (`_GRECAPTCHA` cookie).
  * Blogger Stats.
  * The Pinterest and share links.
* **Wrong or soft statements.**
  * "This site **may** show ads" (line 8): ads do run.
  * YouTube: "When a video loads or plays" (line 18) is accurate. The draft makes it explicit that cookies are set **when the page loads**.
* **CalOPPA.** CalOPPA has no size threshold. It requires a statement of how the site responds to **Do Not Track** signals, and a statement on whether third parties collect data across sites over time. The DNT statement is missing.
* **CCPA/CPRA and other state laws.**
  * Nothing is said about these rights.
  * "We do not sell personal data" (line 23) is incomplete. Under CPRA, personalized-ad cookies can count as "sharing" for cross-context behavioral advertising.
  * At ~350 views a week the CCPA thresholds are almost certainly not met. The draft says so honestly and still honors the requests.
* **Also missing:** retention, an EEA/UK rights paragraph, and a sentence covering the Associates policy's privacy-policy requirement (third parties, including Amazon, may place or read cookies).
* **Fix.** Use the full replacement in §3.2.

### MAJOR 3: The EU consent statement is not verified.

* **What the page says.** `privacy-policy.html:13`: "Visitors in the EEA, the UK and Switzerland are asked for consent through **Google's certified consent message**".
* **Why it matters.** Blogger's own cookie notice is not a Google-certified CMP. If the AdSense "European regulations" message is not published, this sentence is false, and EEA ad serving is limited anyway.
* **Fix.**
  * Owner: open AdSense, then Privacy & messaging, then European regulations, and confirm the message is **Published**.
  * Keep the sentence only if it is. The draft marks it `IF-EU-MESSAGE`.

### MAJOR 4: The commission claim is unverified and incomplete.

* **What the pages say.** `affiliate-disclosure.html:8` and `how-we-rank.html:16`: "Amazon pays the same category rate regardless of brand."
* **Why it is a problem.** Amazon's own devices (Ring, Echo, Kindle) appear in our guides: the doorbells, Alexa+ speakers and Kindle-vs-Kobo posts. The Associates fee table lists Amazon devices on their own lines. Third-party copies show different rates by year and marketplace, and the official US figures were not confirmed. ([US statement](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ/), [getlasso.co 2026 guide](https://getlasso.co/amazon-affiliate-commission-rate/), [Geniuslink history](https://geniuslink.com/blog/?p=980). Search only: I did not open amazon.com pages.)
* **What else should be disclosed.** Commission rates *do* steer which **categories** we cover: `daily/strategy-2026-10.md:138-142` ("수수료 구조 → 주제 선택", Kitchen/Automotive 4.5% first) and `daily/README.md:166` ("favour the first two"). Full transparency means saying so.
* **Fix.** The §3.1 and §3.4 text says: commission rates influence which categories we cover, never which product wins inside a guide; we do not look up per-product rates when ranking.

### MAJOR 5: How We Rank leaves out the methods the posts actually use, and leaves out the AI workflow.

* **What is missing.** `how-we-rank.html` lists inputs and weights. It does not mention any of these:
  * the CPSC recall check (30/48 posts name CPSC; `daily/README.md:19`; Recall Check page: "240 recalls … from the U.S. Consumer Product Safety Commission");
  * the 3-year/running cost (22/48 posts; the verdict box rule in `daily/README.md:122`);
  * the model-number trap (23/48 posts);
  * the non-Amazon price lines (Price Check page: "We never quote prices from Amazon").
* **The proposal's 5-step structure is right.** Most of its details are wrong for this site (see §2).
* **Other gaps.** The page does not say that retailer pages sometimes block our tools, so owner themes come from search snippets. The posts say this, and the method page should too. It also never mentions AI drafting.
* **Fix.** Use §3.4.

### MINOR

1. **Amazon cookie window** (`privacy-policy.html:16`). "up to 24 hours" is incomplete. Items added to the cart in that window can still count later. Our own notes say 89 days (`daily/strategy-2026-10.md:144`); Amazon's help says the cart may last up to 90 days. Use the wording in §3.2.
2. **Two YouTube channels.** The Follow page links YouTube **@ubuntu29** (`brand/pages/follow.html:11, :29`). That resolves to channel `UCqSAJV1MDv3l0lIebQbEL7Q`, *not* Prof H Lab (`UC_U8SBTCVsVrJc-yyBuv4-Q` = @profhlab, which is in the About JSON-LD `sameAs`). Owner: confirm which channel the Follow page should name. If it is Prof H Lab, change both links to `https://www.youtube.com/@profhlab`.
3. **Email frequency is inconsistent on the Follow page.** It promises "one email a week" and also "Send more than two emails a week" (under "never"). Make it "more than one email a week".
4. **No site-wide disclosure in the template.** The home page has 0 "Associate" strings. All 48 posts carry the statement, so this is compliant, but a footer gadget is cheap insurance (already suggested in `daily/strategy-2026-10.md:134`). Gadget text: `Verdict Picks is reader-supported. As an Amazon Associate I earn from qualifying purchases. The site also shows Google ads. <a href="/p/affiliate-disclosure.html">How we make money</a> · <a href="/p/privacy-cookie-policy.html">Privacy</a>`.
5. **YouTube embeds use `youtube.com/embed`** (47 posts). Switching the publisher to `https://www.youtube-nocookie.com/embed/<id>` (privacy-enhanced mode) stops the YouTube cookies on page load. The privacy draft has an `IF-NOCOOKIE` variant.
6. **The About source list does not reflect actual use.** It names Vacuum Wars (4 posts) and TechGearLab (6) but not the sources the posts actually rely on. Counts by post: Consumer Reports 40/48, CPSC 30, Wirecutter 28, Tom's Guide 16, RTINGS 11, America's Test Kitchen 10. §3.3 lists these with counts.
7. **Pseudonymous author.** "Prof. H" matches profhlab.com/about ("a professor of AI and robotics, a former Samsung researcher, and the author of dozens of textbooks"), but none of this can be verified from outside. Optional owner decision: link one verifiable credential, such as a publisher's author page. No change is needed for compliance.
8. **The Contact page sets no reply expectation and gives no privacy-request steps.** See §3.5.

## 2. Proposal D, item by item

| Proposal item | Decision | Why (evidence) |
|---|---|---|
| About headline "Tested by Data. Distilled into One Clear Verdict." | **Reject "Tested"; adapt** to "Checked against published tests. Distilled into one clear verdict." | Brief: "tested" claims are false. About:44 says "We research; we do not lab-test"; posts say "we did not test". |
| About: synthesis of **ATK, Consumer Reports, CNET, Yale** | **Adapt** | CR 40/48 and ATK 10/48 are real. **CNET is in 5 posts and Yale in 1** (the SAD-lamp lux study), so they are not core sources. Use the counted list (Minor 6). |
| About: cross-check owner reports at **Target/Walmart/Best Buy/Costco** | **Adapt** | Walmart 46, Target 43 and Best Buy 34 posts are real. Costco (27) is mostly a **price** source. Home Depot (24) is missing from the proposal. Add the snippet caveat. |
| "**thousands of verified owner reports**" | **Reject** | No post counts thousands, and nothing is "verified" by us. Several posts say retailer pages blocked us and snippets were used. |
| How We Rank 1: lab-data audit | **Adopt** as "Lab-data check" | Matches how-we-rank:8 and the About bullets. |
| How We Rank 2: **CPSC + NFPA** cross-check | **Adopt CPSC; NFPA only for fire-risk products** | CPSC is in 30/48 posts plus Recall Check; the rule is in `daily/README.md:19`. **NFPA is in 3 posts** (space heater, heated blanket recalls, heated-pad cost), so it is not a general step. |
| How We Rank 3: 3-year TCO, example "**$39.99 doorbell + $4.99/month = $219.63**" | **Adopt the step; replace the example** | The arithmetic is from our own research table (`research/daily-2026-11-11-doorbells-prices.md:102`, monthly billing), but the **post's** headline figure is **$189.96** (annual Ring Solo, 3 × $49.99 + $39.99; doorbell post verdict box and line 101 of the research). The example must quote the post: $189.96, with $219.63 shown only as "if billed monthly". The $39.99 is a ring.com/Target price dated Nov 11, 2026 (not Amazon), so it may be stated with source and date. |
| How We Rank 4: model-number trap audit | **Adopt** | 23/48 posts; it is a line in the verdict box. |
| How We Rank 5: price lines "across **Amazon**, Target, Walmart, Best Buy and maker stores" | **Adopt without Amazon** | We never state Amazon prices (Associates policy, `daily/README.md:9`, Price Check page). The button shows Amazon's price. |
| Privacy: **AdSense "DART" cookies** | **Adopt AdSense, reject "DART"** | AdSense is live. "DART" is a retired DoubleClick name. Google's current required text (third-party vendors including Google use cookies; Ads Settings opt-out) is already in privacy:10-12 and stays. |
| Privacy: Amazon cookies | **Keep and refine** | privacy:16 is right; add the cart window. |
| Privacy: YouTube embeds | **Keep and sharpen** | Cookies are set on page load (observed). |
| Privacy: **CCPA/CPRA** | **Adopt, honestly scoped** | We are probably below the thresholds; we honor the requests anyway; personalized ads may be "sharing". |
| Privacy: **GDPR** | **Adopt, short** | EEA visitors exist and see Google's notice. Add rights and legal bases. Google is an independent controller for its own services. |
| Privacy: children | **Keep and extend** | COPPA under-13. The Toon art is cartoon-style, so state that it is for adult shoppers. YouTube uploads are already `selfDeclaredMadeForKids: False` (`scripts/youtube_upload.py:62`). |
| Compliance C: "privacy page must mention Google/DART cookies" | Adopted in substance (above) | |
| Compliance C: Amazon links never on Reddit/YouTube | Already true | No `amazon.com`/`amzn` in `shorts/*.json` or `pinterest/*.md`. State it in the disclosure. |
| Kit email section | **Prepare, gate** | Not live. The draft block `IF-KIT` goes in the same day the form goes live. The sentence "We do not collect email addresses unless you write to us" must change then. |
| GA4 section | **Prepare, gate** | Not live. The draft block `IF-GA4` goes in the same day the Measurement ID is added in Blogger. |

## 3. Recommended final texts (HTML, ready to paste)

Conventions:

* Each block below replaces the whole page body, unless the block says otherwise. The Blogger page titles and URLs stay the same.
* Text in `<!-- IF-… -->` … `<!-- /IF-… -->` goes live only when that condition is true. Delete the comment markers when you include a block.
* `[…]` marks an owner fill-in.

### 3.1 Affiliate Disclosure (`/p/affiliate-disclosure.html`)

```html
<!-- Blogger → Pages → "Affiliate Disclosure" → HTML view → paste -->
<div style="max-width:760px;margin:0 auto;font-size:17px;line-height:1.65;color:#222;">
<p><em>Last updated: [December 2026]</em></p>
<p>Verdict Picks is reader-supported. This page explains every way the site earns money and how we keep that money away from our verdicts.</p>
<p><strong>Verdict Picks is a participant in the Amazon Services LLC Associates Program</strong>, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com.</p>
<p style="padding:12px 16px;background:#F7F5F0;border-left:4px solid #1E8E5A;"><strong>As an Amazon Associate I earn from qualifying purchases.</strong></p>
<h3 style="color:#1B2A41;">How the site earns</h3>
<ul>
<li><strong>Amazon commissions.</strong> When you click an Amazon link on this site and buy something, Amazon may pay us a commission. <strong>You pay exactly the same price</strong> as you would without the link.</li>
<li><strong>Google ads.</strong> The site shows ads served by Google AdSense. Google, not us, picks the ads you see; an ad is not a recommendation. See our <a href="/p/privacy-cookie-policy.html">Privacy &amp; Cookie Policy</a> for the cookies ads use and how to turn off personalized ads.</li>
<li>That is all. We do not accept payment for placement, sponsored rankings, paid reviews or free review units.</li>
</ul>
<h3 style="color:#1B2A41;">How we keep money out of the verdict</h3>
<ul>
<li><strong>The evidence picks the winner.</strong> A guide's picks come from published tests, safety records, running costs and owner reports (<a href="/p/how-we-rank-products.html">how we rank</a>). We do not look up what an individual product pays us when we rank it, and we never change a pick for a higher commission.</li>
<li><strong>Honest about topics.</strong> Amazon pays different rates in different categories, so commission rates do influence <em>which categories</em> we choose to cover. They do not influence which product wins inside a guide.</li>
<li><strong>We link the losers too.</strong> Products we tell you to skip are also linked, so you can see them for yourself.</li>
<li><strong>Amazon-made products.</strong> When a guide compares an Amazon device (Ring, Echo, Kindle) with a rival, the verdict follows the same evidence and the same three-year cost arithmetic as any other brand.</li>
</ul>
<h3 style="color:#1B2A41;">How to spot a paid link</h3>
<ul>
<li>Every guide opens with an affiliate notice, and Amazon buttons and links are marked <strong>(paid link)</strong>.</li>
<li>We never state Amazon's price, star rating or review count. The button opens Amazon, where today's price is shown. Prices you read in a guide come from other US stores or the maker, with the source and date.</li>
<li>Our YouTube videos, Pinterest pins and email digest do not contain Amazon links. They link to the guide, where the disclosure sits next to the links.</li>
</ul>
<h3 style="color:#1B2A41;">Other links</h3>
<p>Links to manufacturers, other stores, review labs, government safety pages and YouTube videos are for reference and are not affiliate links unless marked. Amazon and the Amazon logo are trademarks of Amazon.com, Inc. or its affiliates.</p>
<p>Questions about this policy: <a href="/p/contact-us.html">contact us</a>.</p>
</div>
```

### 3.2 Privacy & Cookie Policy (`/p/privacy-cookie-policy.html`)

```html
<!-- Blogger → Pages → "Privacy & Cookie Policy" → HTML view → paste. Contact address: profhlab@gmail.com.
     Blocks marked IF-… go live only when that service is live; delete the markers when you include one. -->
<div style="max-width:760px;margin:0 auto;font-size:17px;line-height:1.65;color:#222;">
<p><em>Last updated: [December __, 2026]</em></p>
<p>Verdict Picks ("we", "us") is an independent buying-guide site for US shoppers at acts39.blogspot.com, run by Prof. H of Prof H Lab and hosted on Google's Blogger platform. This policy explains what data is collected when you visit, who collects it, why, and your choices. Questions: <a href="mailto:profhlab@gmail.com">profhlab@gmail.com</a>.</p>

<h3 style="color:#1B2A41;">In short</h3>
<ul>
<li>You can read every page without giving us any personal information.</li>
<li>We run no analytics of our own<!-- IF-GA4 --> other than Google Analytics (section 8)<!-- /IF-GA4 -->.</li>
<li>Google (Blogger hosting, AdSense ads, YouTube videos, comment spam protection) and GitHub (which hosts our images) receive standard technical data, such as your IP address, when a page loads.</li>
<li>Google shows ads here and may use cookies to personalize them; you can turn that off.</li>
<li>Amazon sets a cookie when you click one of our Amazon links, so it can pay us a commission.</li>
<li>We do not sell personal information for money, and we never share email addresses.</li>
</ul>

<h3 style="color:#1B2A41;">1. Information we handle ourselves</h3>
<ul>
<li><strong>Email you send us.</strong> Your address and message, used only to reply and to fix what you report. Kept in our mailbox until it is no longer needed; deleted on request.</li>
<li><strong>Comments.</strong> Blogger stores your comment with your Google profile name and the time. Comments are moderated, and you can delete your own at any time.</li>
<li><strong>Blogger Stats.</strong> Blogger shows us totals: page views, referring sites, countries, browsers and operating systems. We cannot see who you are from these numbers.</li>
<!-- IF-KIT -->
<li><strong>Email list.</strong> If you subscribe to the Saturday "Buy or Wait" email, see section 9.</li>
<!-- /IF-KIT -->
</ul>

<h3 style="color:#1B2A41;">2. Blogger (Google), our host</h3>
<p>Blogger, operated by Google LLC, receives standard server data (IP address, browser type, pages visited, referring page, time) and sets cookies needed to run and protect the site. Pages also load Google Fonts, and the comment form uses Google reCAPTCHA to stop spam; reCAPTCHA sets a cookie and checks your browser and device. How Google uses data from sites that use its services: <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener" target="_blank">policies.google.com/technologies/partner-sites</a>. Google's Privacy Policy: <a href="https://policies.google.com/privacy" rel="nofollow noopener" target="_blank">policies.google.com/privacy</a>.</p>

<h3 style="color:#1B2A41;">3. Advertising (Google AdSense)</h3>
<p>This site shows ads served by Google AdSense.</p>
<ul>
<li>Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites.</li>
<li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the Internet.</li>
<li>Google and other ad vendors may therefore collect information about your browsing across websites over time. Google also checks ad traffic for fraud (requests to adtrafficquality.google).</li>
<li>You may opt out of personalized advertising at <a href="https://adssettings.google.com" rel="nofollow noopener" target="_blank">Google Ads Settings</a>. You can opt out of some other vendors' use of cookies for personalized advertising at <a href="https://optout.aboutads.info/" rel="nofollow noopener" target="_blank">aboutads.info</a> (YourAdChoices). You will still see ads, but they will not be based on your browsing.</li>
<!-- IF-EU-MESSAGE (keep only if AdSense → Privacy & messaging → European regulations message is Published) -->
<li>Visitors in the European Economic Area, the UK and Switzerland are asked for consent through Google's certified consent message before cookies are used for personalized ads.</li>
<!-- /IF-EU-MESSAGE -->
<!-- IF-US-MESSAGE (keep only if AdSense → Privacy & messaging → US state regulations message is Published) -->
<li>Visitors in US states with privacy laws can use the "Do not sell or share my personal information" link that Google's message adds to every page.</li>
<!-- /IF-US-MESSAGE -->
</ul>

<h3 style="color:#1B2A41;">4. Amazon Associates links</h3>
<p>Product links go to Amazon.com through the Amazon Associates program. Third parties, including Amazon, may place or read cookies in your browser when you click. Amazon uses its cookie to credit a purchase to this site, normally within 24 hours of your click, and longer for items you add to your cart in that window. Amazon's use of your data is governed by the <a href="https://www.amazon.com/privacy" rel="nofollow noopener" target="_blank">Amazon Privacy Notice</a>. We receive only aggregate reports (clicks, items ordered, commissions); we never receive your name, address or payment details.</p>

<h3 style="color:#1B2A41;">5. Embedded YouTube videos</h3>
<p>Most guides embed YouTube videos. <!-- default: -->When a page with a video loads, YouTube (Google) may set cookies in your browser even if you do not press play, and it collects viewing data when you do.<!-- IF-NOCOOKIE (after the publisher switches to youtube-nocookie.com): We embed videos in YouTube's privacy-enhanced mode, so YouTube does not use cookies to personalize your experience until you play a video; once you play it, YouTube collects viewing data. /IF-NOCOOKIE --> See <a href="https://policies.google.com/privacy" rel="nofollow noopener" target="_blank">Google's Privacy Policy</a>.</p>

<h3 style="color:#1B2A41;">6. Images served by GitHub Pages</h3>
<p>Our pictures and some page assets load from GitHub Pages (actsb.github.io), a service of GitHub, Inc. GitHub receives your IP address and browser data when an image loads and logs visitor IP addresses for security. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="nofollow noopener" target="_blank">GitHub General Privacy Statement</a>.</p>

<h3 style="color:#1B2A41;">7. Share buttons, Pinterest and Google favorites</h3>
<p>"Save to Pinterest" and the Facebook, X and email share buttons are plain links: nothing is sent to those services until you tap one. When you do, that service's privacy policy applies. The same goes for the "Add Verdict Picks to your Google favorites" link and for "Follow on Blogger", both of which use your Google account.</p>

<!-- IF-GA4 -->
<h3 style="color:#1B2A41;">8. Google Analytics</h3>
<p>We use Google Analytics 4 to count visits and see which guides readers return to. It sets first-party cookies (named _ga) and records pages viewed, how you arrived (including tags such as utm_source=kit on links in our email), device type and approximate location derived from your IP address. Google Analytics does not log or store IP addresses. We do not use it to identify you, and we have [turned off Google signals and set data retention to 2 months]. You can block it with the <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow noopener" target="_blank">Google Analytics opt-out browser add-on</a> or by blocking cookies.</p>
<!-- /IF-GA4 -->

<!-- IF-KIT -->
<h3 style="color:#1B2A41;">9. Our email list (Kit)</h3>
<p>If you sign up for the Saturday "Buy or Wait" email, your email address (and first name, if you give it) is stored by Kit (Kit.com, formerly ConvertKit), the service that sends it. Kit also records when and where you signed up (including your IP address) and whether you confirmed, and it tracks opens and link clicks so we can see which parts are useful. We use your address only to send that email; we never sell or share it. Every email has an unsubscribe link, and we delete your address on request. Kit's privacy policy: <a href="https://kit.com/privacy" rel="nofollow noopener" target="_blank">kit.com/privacy</a>.</p>
<!-- /IF-KIT -->

<h3 style="color:#1B2A41;">10. Your choices</h3>
<ul>
<li><strong>Cookies.</strong> You can block or delete cookies in your browser; the site still works, but Amazon cannot credit a purchase to us.</li>
<li><strong>Ads.</strong> Turn off personalized ads at Google Ads Settings or YourAdChoices (section 3).</li>
<li><strong>Do Not Track.</strong> There is no agreed standard for Do Not Track signals, so this site does not change what it does when a browser sends one.<!-- IF-US-MESSAGE --> Google's US state privacy message on this site lets you opt out of the sale or sharing of your data for ads.<!-- /IF-US-MESSAGE --></li>
<li><strong>EU/UK visitors</strong> see Google's cookie notice on first visit; your choices there apply to Google's cookies.</li>
</ul>

<h3 style="color:#1B2A41;">11. Your US state privacy rights (California and other states)</h3>
<p>Verdict Picks is a small site and may fall below the thresholds at which the California Consumer Privacy Act (as amended by the CPRA) and similar laws in other states apply. We honor these requests from any US visitor anyway.</p>
<ul>
<li><strong>What is collected, and from where:</strong> identifiers (IP address, cookie and device IDs; your email address if you write to us<!-- IF-KIT --> or subscribe<!-- /IF-KIT -->), internet activity (pages viewed, links and ads clicked), and approximate location from your IP address. These come from your browser and from you. Google may draw inferences about your ad interests; we do not. We do not collect sensitive personal information.</li>
<li><strong>Who receives it, and why:</strong> Google (hosting, security, ads<!-- IF-GA4 -->, analytics<!-- /IF-GA4 -->), GitHub (image hosting), Amazon (when you click a link: purchase credit)<!-- IF-KIT -->, Kit (sending the email you asked for)<!-- /IF-KIT -->.</li>
<li><strong>Sale and sharing:</strong> we do not sell personal information for money. Letting Google's personalized-ad cookies run on this site may count as "sharing" for cross-context behavioral advertising under California law. To opt out, use Google Ads Settings or YourAdChoices<!-- IF-US-MESSAGE -->, or the "Do not sell or share my personal information" link on any page<!-- /IF-US-MESSAGE -->, or email us. We do not knowingly sell or share data of anyone under 16.</li>
<li><strong>Your rights:</strong> to know what we hold about you, to get a copy, to correct it, to delete it, and to opt out of sale or sharing, without being treated differently for asking.</li>
<li><strong>How to ask:</strong> email <a href="mailto:profhlab@gmail.com">profhlab@gmail.com</a> with "Privacy request" in the subject. We verify requests by matching the email address involved, may ask one follow-up question, and reply within 45 days. An authorized agent may ask on your behalf with your signed permission. Most site data is held by Google, GitHub and Amazon rather than by us; we will tell you where to make requests to them.</li>
<li><strong>California "Shine the Light":</strong> we do not share personal information with third parties for their own direct marketing.</li>
</ul>

<h3 style="color:#1B2A41;">12. Visitors from the EEA, the UK and Switzerland</h3>
<p>We handle your email and comments to answer you and run the site (legitimate interests), and advertising cookies are used only with the consent you give in Google's notice. Google acts as an independent controller for the data its services collect. You can ask us for access, correction, deletion, restriction or a copy of data we hold, object to our use of it, and complain to your data protection authority. Data is processed in the United States.</p>

<h3 style="color:#1B2A41;">13. Children</h3>
<p>This site is written for adult shoppers and is not directed at children under 13. Our comic, Verdict Picks Toon, is a cartoon-style explainer for adults, and our YouTube videos are marked "not made for kids". We do not knowingly collect personal information from children under 13; if you believe a child has sent us information, email us and we will delete it.</p>

<h3 style="color:#1B2A41;">14. Keeping data</h3>
<p>Emails are kept until the matter is closed and then deleted when no longer needed, or sooner on request. Comments stay until you or we delete them.<!-- IF-KIT --> Subscriber addresses stay until you unsubscribe or ask us to delete them.<!-- /IF-KIT --> Data held by Google, GitHub and Amazon is kept under their own policies.</p>

<h3 style="color:#1B2A41;">15. Other sites, changes and contact</h3>
<p>Links to other sites (stores, makers, review labs, Prof H Lab at profhlab.com) are governed by their own policies. If we change this policy we will post the new version here and update the date at the top; if a change affects email subscribers, we will tell them by email. Questions or requests: <a href="mailto:profhlab@gmail.com">profhlab@gmail.com</a>.</p>
</div>
```

Notes for whoever publishes this:

* With IF-GA4 or IF-KIT left out, sections 8 and 9 disappear. Renumbering is optional; the cross-references in the summary sit inside the same IF blocks.
* AdSense's required statements (the first two bullets of section 3, plus the Ads Settings opt-out) are kept word-for-word from the current page.

### 3.3 About Verdict Picks (`/p/about-verdict-picks.html`)

Keep these parts of `brand/pages/about.html` as they are:

* lines 1-27, the `<style>` block;
* line 51, the "Start here" cards;
* line 57, the JSON-LD.

Replace lines 29-50 and 52-56 with the following, keeping the line-51 block where the comment says.

```html
<!-- Blogger → Pages → "About Verdict Picks" → HTML view → paste -->
<div style="max-width:760px;margin:0 auto;font-size:17px;line-height:1.65;color:#222;">
<p style="font-size:20px;color:#1B2A41;"><strong>Checked against published tests. Distilled into one clear verdict.</strong></p>
<p>Search for a robot vacuum and you get dozens of brands, suction numbers that seem to double every year, and glowing reviews next to furious ones for the same product. Somewhere in there is the right answer for your home. Finding it takes hours most people don't have. So we do the hours.</p>
<h3 id="prof-h" style="color:#1B2A41;">Who is behind Verdict Picks</h3>
<p>Verdict Picks is edited by <strong>Prof. H</strong>, a professor of AI and robotics, a former Samsung researcher and the author of dozens of textbooks on AI and automation. Prof. H also runs <a href="https://profhlab.com/about/">Prof H Lab</a>, which explains AI tools and home robots. Verdict Picks is where those explanations turn into a buying decision.</p>
<p><strong>Where that background counts:</strong> robot vacuums and mops, smart glasses, earbuds, power stations and other products built from sensors, batteries and software. There the guides read spec sheets, lab data and failure reports the way an engineer does. <strong>Where it does not:</strong> bidets, pillows, dog beds and kitchen tools. For those, Prof. H is the editor, and every verdict rests on published tests, the makers' manuals and owner reports, each one cited and dated.</p>
<h3 style="color:#1B2A41;">How a guide is made</h3>
<p><strong>Guides are researched and drafted by an AI workflow that Prof. H designed and supervises.</strong> The workflow follows a written rulebook: every number carries its source and date, experts are real and linked, nothing is called "tested" unless we tested it, and Amazon prices, ratings and reviews are never used. Automatic checks block a guide that breaks those rules. Guides are published by that workflow; Prof. H reads each one after it goes live and corrects or updates it when something is wrong. <!-- If the owner switches to approving each guide before it goes live, replace the last sentence with: "Prof. H reads and approves each guide before it is published." --></p>
<p>For every category we cover, the workflow and the editor:</p>
<ul>
<li><strong>Map the market</strong>: the brands that matter in the US, what each one is actually good at, and what it charges for it.</li>
<li><strong>Check the spec sheets against independent tests.</strong> The outlets our 48 guides draw on most (as of December 5, 2026) are Consumer Reports (named in 40), Wirecutter (28), Tom's Guide (16), RTINGS (11) and America's Test Kitchen (10), plus university and professional-body research where it exists. A marketing number is not a measurement.</li>
<li><strong>Check safety.</strong> We search U.S. Consumer Product Safety Commission recalls for heaters, heated bedding, batteries, chargers, kitchen appliances, cleaners and pet products (30 of 48 guides cite the CPSC), and we keep every recall in our categories on <a href="/p/recall-check.html">Recall Check</a>.</li>
<li><strong>Read the owner reviews, especially the bad ones</strong>, at Walmart, Target, Best Buy, Home Depot and the makers' own stores, plus long-term owner threads on Reddit and forums. That is where the hair tangles, app bugs and dead-on-arrival support live. When a store's pages block our tools, we work from search-result snippets and the guide says so. We report recurring themes, not a count of reviews.</li>
<li><strong>Do the cost arithmetic.</strong> Where a product needs a plan, refills or electricity, the guide works out what it costs over three years, from sourced and dated numbers.</li>
<li><strong>End with a verdict.</strong> Not a list of twenty links: a specific pick for each kind of household and budget, plus the products we think you should skip.</li>
</ul>
<h3 style="color:#1B2A41;">What we do and do not do</h3>
<ul>
<li><strong>We research; we do not lab-test.</strong> Guides are built from published tests, manuals, owner reviews, recall records and price reports. Unless a guide says otherwise, we have not handled the product ourselves, and we say when we could not open a source.</li>
<li><strong>Real product photos only.</strong> Product pictures are our own photos or the makers' official press photos, shown whole and credited; we never use Amazon's or other retailers' images. Charts, step-by-step drawings and the host, Vera, are original illustrations made for this site, and Vera is not a real person. The Verdict Picks Toon comic is drawn with AI (Google Gemini); its characters are fictional and never claim to have used a product.</li>
<li><strong>Numbers you can check.</strong> Every number is attributed and dated, and anything we could not confirm is marked unverified.</li>
<li><strong>Prices.</strong> Prices in our guides come from other US stores or the maker, with the source and date. We never state Amazon's price; the Amazon button shows today's price, and that is the one that applies.</li>
</ul>
<h3 style="color:#1B2A41;">Who we are</h3>
<p>Verdict Picks is an independent publication written for shoppers in the United States, run by Prof. H alongside <a href="https://profhlab.com/">Prof H Lab</a>. We are not owned by, sponsored by, or affiliated with any manufacturer. Brands do not pay for placement, and they cannot buy a ranking.</p>
<!-- keep the existing "Start here" block (old line 51) here, unchanged -->
<h3 style="color:#1B2A41;">How we make money</h3>
<p>Two ways. When you buy through an Amazon link on this site we may earn a commission at no extra cost to you, and the site shows ads served by Google. Neither one picks the winner: the evidence does. <a href="/p/affiliate-disclosure.html">Full disclosure here</a>, and <a href="/p/how-we-rank-products.html">here is exactly how we rank products</a>.</p>
<h3 style="color:#1B2A41;">Something wrong?</h3>
<p>If we got a spec wrong, a product was updated, or your experience contradicts what we wrote, <a href="/p/contact-us.html">tell us</a>. We update guides when the facts change and show the update date at the top of the post.</p>
</div>
```

JSON-LD (line 57): no change is needed. If the byline becomes "Edited by", the Person node can stay as it is.

### 3.4 How We Rank Products (`/p/how-we-rank-products.html`)

```html
<!-- Blogger → Pages → "How We Rank Products" → HTML view → paste -->
<div style="max-width:760px;margin:0 auto;font-size:17px;line-height:1.65;color:#222;">
<p><strong>Short version:</strong> we rank on published evidence, we weight what matters to owners after month three, we do the three-year cost arithmetic, and we tell you who each product is <em>not</em> for. We do not run our own lab tests; when a guide says something was measured, it names who measured it.</p>

<h3 style="color:#1B2A41;">The five checks behind every verdict</h3>
<ol>
<li><strong>Lab-data check.</strong> We compare the maker's spec sheet with measurements from outlets that publish their methods (for example pickup percentages, measured suction, battery run time, noise, light output at a stated distance). A spec that no independent test supports is labeled as the maker's claim.</li>
<li><strong>Safety and recall check.</strong> For heaters, heated bedding, power banks, batteries, chargers, kitchen appliances, cleaners and pet products we search U.S. Consumer Product Safety Commission recalls for the brand and model. We never recommend a model under an open recall, and every recall in our categories since January 2025 is on <a href="/p/recall-check.html">Recall Check</a>. For fire risks such as space heaters we add the safety guidance of the CPSC and the National Fire Protection Association (NFPA).</li>
<li><strong>Three-year cost.</strong> Where a product needs a subscription, refills, filters or electricity, we add it up: <em>purchase price + 36 months of the cheapest plan or consumables that make it work + energy at a cited US electricity rate</em>. The purchase price comes from another US store or the maker, with its date. Example from our <a href="/2026/11/video-doorbells-without-subscription.html">doorbell guide</a>: the Ring Battery Doorbell 2K was $39.99 at ring.com and Target on November 11, 2026, and saving video needs Ring Solo at $49.99 a year, so three years cost <strong>$189.96</strong> (or $219.63 if you pay $4.99 monthly instead); the eufy E340 stores video inside the doorbell, so its three-year cost is its price, $119.99 at Target the same day.</li>
<li><strong>Model-number trap check.</strong> We name the exact model and the look-alikes that are easy to buy by mistake (older generations, retailer-only variants, "Plus" and "Pro" versions that change the answer), so you can match the model number before you pay.</li>
<li><strong>Price lines.</strong> For each pick, <a href="/p/price-check.html">Price Check</a> gives a "good" price and a "great" price, built from dated prices at Walmart, Target, Best Buy, Costco, Home Depot, the maker's store and past sale events. We never quote Amazon prices; the Amazon button shows today's price, and you compare it with our lines.</li>
</ol>

<h3 style="color:#1B2A41;">How much each input counts</h3>
<table style="width:100%;border-collapse:collapse;font-size:15px;">
<thead><tr style="background:#F7F5F0;"><th style="text-align:left;padding:8px;border:1px solid #ddd;">Input</th><th style="text-align:left;padding:8px;border:1px solid #ddd;">How much it counts</th><th style="text-align:left;padding:8px;border:1px solid #ddd;">What we look at</th></tr></thead>
<tbody>
<tr><td style="padding:8px;border:1px solid #ddd;">Independent lab tests</td><td style="padding:8px;border:1px solid #ddd;">Most</td><td style="padding:8px;border:1px solid #ddd;">Measured performance from outlets that publish their methods.</td></tr>
<tr><td style="padding:8px;border:1px solid #ddd;">Owner reviews</td><td style="padding:8px;border:1px solid #ddd;">A lot</td><td style="padding:8px;border:1px solid #ddd;">Recurring themes in owner reviews at stores other than Amazon (Walmart, Target, Best Buy, Home Depot, the maker's own store), long-term owner threads on Reddit and forums, and expert long-term tests. A theme counts when it shows up repeatedly across independent reviewers, not once. When a store's pages block our tools we read search-result snippets instead, and the guide says so. We do not use Amazon customer reviews, star ratings or prices.</td></tr>
<tr><td style="padding:8px;border:1px solid #ddd;">Safety record</td><td style="padding:8px;border:1px solid #ddd;">Can veto</td><td style="padding:8px;border:1px solid #ddd;">Open recalls rule a model out; a brand's recent recalls are named when they matter to the buyer.</td></tr>
<tr><td style="padding:8px;border:1px solid #ddd;">Value</td><td style="padding:8px;border:1px solid #ddd;">Some</td><td style="padding:8px;border:1px solid #ddd;">Typical street price at other stores, sale history, and the three-year cost.</td></tr>
<tr><td style="padding:8px;border:1px solid #ddd;">Support and longevity</td><td style="padding:8px;border:1px solid #ddd;">Some</td><td style="padding:8px;border:1px solid #ddd;">Warranty terms, parts availability, firmware and app track record, company stability.</td></tr>
</tbody></table>
<p style="font-size:15px;color:#555;">These are priorities, not a scoring formula. When a category has no independent lab test (a heated throw, for example), owner reports, manuals and safety bodies carry that weight, and the guide says so.</p>

<h3 style="color:#1B2A41;">What does not affect a ranking</h3>
<ul>
<li><strong>Commissions.</strong> We do not look up what an individual product pays us when we rank it, and we never change a pick for a higher commission. Commission rates do influence which categories we choose to cover; see the <a href="/p/affiliate-disclosure.html">affiliate disclosure</a>.</li>
<li><strong>Ads.</strong> Google chooses the ads on this site; advertisers have no say in our guides.</li>
<li><strong>Review units and payments.</strong> We do not accept free products or payment from manufacturers; if that ever changes, the post will say so.</li>
<li><strong>Star ratings alone.</strong> A product whose many reviews keep naming the same failure ranks below one whose complaints are scattered and minor.</li>
</ul>

<h3 style="color:#1B2A41;">How to read our verdicts</h3>
<ul>
<li><strong>Best Overall</strong>: the product we would buy for a typical US home within the category's normal price range.</li>
<li><strong>Best Value</strong>: most of the flagship experience at a much lower price.</li>
<li><strong>Budget Pick</strong>: the cheapest product we would actually recommend, with its compromises named.</li>
<li><strong>Use-case picks</strong> (pets, carpet, large homes, quiet and so on): the winner for that one priority.</li>
<li><strong>Skip</strong>: popular products we think you should avoid, and why.</li>
</ul>

<h3 style="color:#1B2A41;">Who does the work</h3>
<p>Guides are researched and drafted by an AI workflow that our editor, <a href="/p/about-verdict-picks.html#prof-h">Prof. H</a>, designed and supervises, following written rules: every number sourced and dated, experts real and linked, nothing called "tested" that we did not test, no Amazon prices, ratings or reviews. Automatic checks block a guide that breaks those rules, and Prof. H reviews published guides and corrects them.</p>

<h3 style="color:#1B2A41;">Corrections and updates</h3>
<p>Guides are refreshed when a new generation ships, when a recall or price change affects the verdict, and at least every six months. The publish and update dates are shown under the title. Anything we could not confirm is marked unverified. If you spot an error, <a href="/p/contact-us.html">contact us</a>.</p>
</div>
```

Notes:

* The "Best Value" line dropped the unsourced "80–90%".
* The "4.6-star with 800 reviews" example was reworded so the methods page carries no star-and-count example at all.

### 3.5 Contact (`/p/contact-us.html`)

```html
<!-- Blogger → Pages → "Contact Us" → HTML view → paste. Contact address: profhlab@gmail.com -->
<div style="max-width:760px;margin:0 auto;font-size:17px;line-height:1.65;color:#222;">
<p>We read every message. The fastest way to reach us is email: <strong><a href="mailto:profhlab@gmail.com">profhlab@gmail.com</a></strong>. We aim to reply within [5] business days.</p>
<h3 style="color:#1B2A41;">Corrections</h3>
<p>Spotted a wrong spec, a discontinued model, a recall we missed, or a price that no longer makes sense? Send the post URL and what changed, with a link to your source if you have one. Corrections are usually live within a few days, and the post's update date changes.</p>
<h3 style="color:#1B2A41;">Owners' experience</h3>
<p>Our guides lean on what owners report months after purchase. If yours contradicts what we wrote, we want to hear it, especially about reliability, support and app issues. We will not publish your name or words without your permission.</p>
<h3 style="color:#1B2A41;">Manufacturers and PR</h3>
<p>We do not accept review units, payments or sponsored placements. Product news, spec sheets, manuals and press photos with usage terms are welcome.</p>
<h3 style="color:#1B2A41;">Privacy requests</h3>
<p>To ask what data we hold about you, to correct or delete it, or to opt out of sale or sharing, email the same address with "Privacy request" in the subject. We verify by the email address involved and reply within 45 days. Details: <a href="/p/privacy-cookie-policy.html">Privacy &amp; Cookie Policy</a>.</p>
<h3 style="color:#1B2A41;">How we make money</h3>
<p>Amazon commissions and Google ads; neither picks the winner. <a href="/p/affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
```

The contact address: `profhlab@gmail.com` is already published live on the Contact, Privacy and Follow pages. It is the brand's role address, not a new personal one. Do not add any other address to the repo. Optional: Blogger's Contact Form gadget lets readers write without seeing the address.

## 4. Owner actions (settings only the owner can make)

1. **AdSense → Privacy & messaging → European regulations:** confirm the message is Published. Then keep `IF-EU-MESSAGE`; otherwise delete it. (Major 3)
2. **AdSense → Privacy & messaging → US state regulations:** create and publish the message. This adds a "Do not sell or share" link. Then keep the `IF-US-MESSAGE` blocks. This is recommended, not required at our size.
3. **Blogger → Settings:**
   * Change Description and Search description (Major 1).
   * Add a footer HTML gadget with the disclosure line (Minor 4).
4. **Decide on review before publish (Blocker 1).** If you will approve each guide before it goes live, use the alternative sentence in §3.3, and the Routine must stop at "built". Otherwise publish §3.3 as written.
5. **GA4 and Kit:** paste the `IF-GA4` / `IF-KIT` blocks and set the date **the same day** each goes live.
   * Kit emails must carry a postal address (CAN-SPAM; a P.O. box is fine, `research/readership-growth-2026-12.md:56`).
   * The Kit form must link the privacy policy (already in the drafted form copy, `readership-growth-2026-12.md:127`).
6. **Follow page YouTube link:** confirm @ubuntu29 vs @profhlab (Minor 2).
7. **Session work (not done here; the brief allows only this report):**
   * Byline "By" → "Edited by" (`scripts/author.py:12`, `daily/template-00-easy.html:3`).
   * Optional `youtube-nocookie.com` embeds in the publisher.
   * Fix the description strings in `brand/blogger-setup-guide.md:16, :64`, `brand/brand-kit.md:10` and `brand/seo-configs.json:74, :111`.
   * Follow page "two emails a week" → "one".

## 5. What is good and should stay

* **The Associates statement is word-exact** ("As an Amazon Associate I earn from qualifying purchases") on the disclosure page and in **all 48 posts**. Amazon links carry `rel="nofollow sponsored noopener"` and "(paid link)" labels. YouTube Shorts and Pinterest pins have no Amazon links.
* **AdSense's required statements** are already in the privacy policy (privacy:10-12). ads.txt is correct.
* **"We research; we do not lab-test"** (about:44), the posts' "we did not test", and the "unverified" markers (30 occurrences). This is the site's strongest trust asset; the proposal's "Tested by Data" would have broken it.
* **The no-Amazon-prices / no-Amazon-ratings rule** is stated plainly on How We Rank, About and Price Check.
* Real product photos with credits, the AI-art disclosure on the Toon page, YouTube `selfDeclaredMadeForKids: False`, and dated "Published / Updated" bylines that link to the author section.
* Live pages match the repo exactly, so the repo is a reliable source of truth for these pages.

Sources for the commission point (search only): [Amazon Associates Standard Commission Income Statement](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ/), [getlasso.co 2026 guide](https://getlasso.co/amazon-affiliate-commission-rate/), [Geniuslink history](https://geniuslink.com/blog/?p=980).
