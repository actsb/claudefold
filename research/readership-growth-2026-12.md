# Readership and community plan — Verdict Picks (acts39.blogspot.com), December 2026

Compiled 2026-12-05 from about 45 web searches and page fetches. It extends `research/strategy-2026-10-traffic.md` (search, Pinterest and channel promotion, already planned) and `daily/strategy-2026-10-29.md` §3.4 (Recall Check, Saturday Price Check refresh). It does not repeat them. The question here is narrower: **how to turn the people who already arrive (about 350 views in 7 days, `daily/traffic-log.md`, 2026-12-01) into readers who come back, and give them a reason to talk to us.**

**Labels.** **[Session]** = a Claude session can build or publish it from this repo (pages, post blocks, scripts, copy, Blogger API). **[Owner]** = needs the owner's accounts, sign-ups, dashboards or judgement. **[official]** = the provider's own page; **[vendor]** = a vendor's own data or marketing; **[3rd]** = blogs, press, forums. Dates are the page's own date, or "undated, read 2026-12-05" when the page shows none. Pages read through a summariser may be paraphrased; open the official page before anything compliance-critical.

---

## Verdict

1. **Open the email list now, on Kit's free plan.** It is the only free plan that combines 10,000 free subscribers, unlimited forms, double opt-in, a raw-HTML form that works in Blogger without a server, and API access. Kit's free plan has **no RSS-to-email** — and that is fine, because the email we promised on the follow page is a hand-checked Saturday digest, not an automatic copy of every post. A session builds the digest from repo data every Friday; the owner reviews and schedules it in Kit (5 minutes).
2. **Email carries no Amazon links and no Amazon branding.** Amazon allows Special Links in opted-in email, but its Trademark Guidelines separately forbid Amazon Marks "in offline material or email", and its content licence covers display "solely on your Site". The follow page already promises "no affiliate links in the email itself". Keep that promise: every email link goes to a blog page.
3. **The retention engine is the Saturday "Buy or Wait" list,** built from what we already maintain: `brand/price-check.json` (verdict changes), Recall Check (new recalls), the week's new guides and the Toon episode. Nothing new to research each week; only to package.
4. **Give a reason to subscribe today, not "someday":** a printable 10-minute fake-deal checklist (delivered by Kit's confirmation email), and a cost-per-year calculator page that is useful on every return visit.
5. **Community at our size = replies, comments, one monthly vote and a reader-question section in posts.** No Facebook group, Discord or forum before about 500 subscribers: an empty room loses people faster than no room.
6. **Measure returns, not views.** Blogger stats cannot show returning visitors. The owner adds a GA4 measurement ID in Blogger settings (10 minutes, supported natively), and we judge the plan by returning users, confirmed subscribers and digest click rate.

---

## 1. What exists today (read 2026-12-05)

* `brand/pages/follow.html` (`/p/follow-verdict-picks.html`): email "not open yet"; promises one email a week (buy-or-wait changes, recalls, new guides), never more than two a week, no affiliate links in email. Lists Follow on Blogger, the Atom/RSS feed, YouTube (@ubuntu29) and the Pinterest save button.
  * **Outdated line to fix [Session]:** "Chrome on Android can also follow the site directly from the browser menu." Google removed the Chrome Follow feature; Search Engine Roundtable reported it on 2025-11-20 [3rd] (https://www.seroundtable.com/google-discover-drops-follow-feature-40463.html).
* `scripts/assemble_post.py` line 367: `FOLLOW = {"email": "", ...}`; `follow_block()` only adds the green "Email me new guides" **link button** when `FOLLOW["email"]` is set. That is a link to an external page, not an inline form. This plan replaces it with an inline form (§4.1) because each extra page loses sign-ups.
* `brand/gadgets/follow-sidebar.html`: sidebar version, no email yet.
* `brand/pages/about.html`: strong method statement (research, not lab tests; AI-assisted, human-checked; Prof. H as editor). No named photo, no update log, no reader-question section.
* Price Check (`brand/price-check.json`): non-Amazon prices only, our own "good"/"great" lines, verdict buy/ok/wait, `checked` date. Recall Check: 222 recalls by category. Toon: 8 episodes plus a Season 1 video. Pinterest auto-pins from the RSS feed.
* Traffic (`daily/traffic-log.md`): 7-day views 13 → 185 → 349 (11-19, 11-27, 12-01), including our own checks. There is no returning-visitor measurement.

---

## 2. Email provider comparison (late 2026)

| | **Kit** (ConvertKit) | **MailerLite** | **Buttondown** | **beehiiv** | **Substack** |
|---|---|---|---|---|---|
| Free subscriber limit | **10,000** [official, Kit Free plan help article, 2026-09-23] | **250 active**, 2,500 emails/month since 2026-06-16 (existing accounts from 07-01) [official pricing page for 250; 2,500 from 3rd: blog.groupmail.io 2026] | **100** [official pricing, read 2026-12-05] | **2,500** (plan "Free", formerly Launch) [official blog 2026-10-01; pricing page read 2026-12-05] | Unlimited (free publications) |
| Form that works on Blogger (no server) | Yes: JavaScript embed or **raw HTML form**, pasted in HTML view [official, help.kit.com "Embedding forms", undated] | Yes (JS embed); 3 active forms on free [3rd] | Yes (simple HTML form) | Yes, "All plans" embed snippet; Custom HTML forms Lite+ [official] | iframe embed only (Settings → Growth features), about 480×320, unstyleable [3rd: supascribe.com, vendor] |
| Double opt-in | Yes: default; on when "Auto-confirm new subscribers" is off; the confirmation ("incentive") email can deliver a bonus [official help, undated] | Yes | Yes | Not stated on pricing pages | Yes (confirmation built in) |
| RSS-to-email | **No on Free** (Creator, $33/mo at 1,000 subs, $390/yr) [official kit.com/plans, read 2026-12-05] | Not confirmed on free; was removed from free in earlier changes | $9/mo add-on [official] | **Not on Free** (Lite/Pro) [official pricing 2026-12-05; RSS-to-Send announced for Max/Enterprise, official product post] | No ongoing RSS import |
| API on free | **Yes** ("API documentation" listed on Free) [official plans page]; v4 `POST /v4/broadcasts` creates a draft or scheduled broadcast [official dev docs, undated]. Whether a free account may create broadcasts through the API is **unconfirmed**; one 3rd-party reference documents a 403 "not authorized" response | Yes | Paid tiers | Paid tiers | No public API |
| Growth features on free | Free and Smart **Recommendations** (other Kit newsletters can recommend ours) [official] | — | — | Referral program and polls are Lite+ [official] | Substack network/app discovery |
| Branding on free | Kit branding | MailerLite branding | Buttondown branding | beehiiv branding (removal Pro only) | Substack |
| Affiliate-link policy | "We do not restrict the use of affiliate links in emails as long as they are properly marked and used responsibly"; content that is **only** affiliate marketing is not a fit; some categories banned [official AUP and help article 4881296, undated] | **"Affiliate marketing" is listed as prohibited content** [official help "Is there any content that MailerLite doesn't allow", undated] | No specific restriction found | No specific restriction found | Allowed ("you are free to use them") per a quoted Substack FAQ [3rd]; claims that Substack strips Amazon links from emails are **unverified** [3rd] |
| Fit for us | **Best** | Too small (250), affiliate-marketing clause | Too small (100) | 2,500 cap, nothing we need on Free that Kit lacks | Separate brand/home; iframe only; list lives inside Substack |

**follow.it** (suggested in `daily/strategy-2026-10-29.md` §4) is the free RSS-to-email option that would send each post automatically. Third-party 2024–2026 reviews report that its free tier **shows ads in each message** and added a **5-second interstitial before "Go to article"** [3rd: https://www.readless.app/blog/blogtrottr-vs-feedrabbit-vs-follow-it-2026 (2026); https://tidbits.com/2024/08/22/comparing-blogtrottr-feedrabbit-and-follow-it-for-receiving-rss-feeds-in-email/ (2024-08-22)]. Ads and a countdown inside a trust-first brand's email are a bad trade, and daily post emails would break the "one a week" promise. **Not recommended.**

### Recommendation: Kit, free plan

* 10,000 free subscribers is 40× MailerLite's free cap and 4× beehiiv's; we will not pay for 12+ months at any realistic growth rate.
* Raw HTML form → we control the markup and can put the form inline in every post via `follow_block()`.
* Double opt-in and bonus delivery are built in.
* Weekly digest without RSS automation: **[Session]** builds the email HTML from repo data; if `KIT_API_KEY` is set and the API accepts it on Free, a script creates a **draft** broadcast; the owner opens Kit, reads it, and schedules it. If the API refuses (403), the session writes `daily/digest/YYYY-MM-DD.html` and the owner pastes it into a new broadcast. Either way a person approves every send.
* When the list passes about 1,000 and the owner wants per-post emails or welcome sequences, Creator costs $33/month ($390/year) [official, 2026-12-05].

**CAN-SPAM requirements [official FTC compliance guide, undated, cited in the October plan]:** honest From and subject, a valid **physical postal address** in every email, a working unsubscribe honoured within 10 business days. Kit requires an address in the footer. **[Owner] decides which address to show**; a P.O. box or a commercial mail-receiving address is acceptable under the FTC guide, and keeps a home address private.

### Amazon Associates rules on email, exactly (Associates Program Policies, "Updated: April 14, 2026", https://affiliate-program.amazon.com/help/operating/policies, read 2026-12-05 through a summariser)

* **Participation Requirements §4 (Promotional limitations):** "You may include Special Links in emails, SMS and direct messaging from your social media Sites" — only where "such communications are solicited (i.e., opted into by the receiving customer)", they comply with the Agreement, the Trademark Guidelines and the Brand Usage Guidelines, and "you are the 'Sender' of each communication containing any Special Links".
* **Same section:** "You will not engage in any Promotional Activities in any offline manner", including using Amazon Marks, Program Content or "any Special Link in connection with any printed material, ebook, mailing, or any oral solicitation."
* **Trademark Guidelines item 3:** Amazon Marks may not be used "(iv) in offline material or email (e.g., in any printed material, mailing, SMS, MMS, attachment to email, or other document, or any oral solicitation)."
* **Content licence (IP License §1):** Program Content may be displayed "solely on your Site". §2: prices and availability only if served by Amazon's link or API. §4(t): no Amazon customer reviews or star ratings except through the API. §6(b): no Program Content "within advertising outside of your Site".

**What this means for us (interpretation, not legal advice):**
* Amazon links in an opted-in email are permitted, but **Amazon's name, logo, images, prices or ratings in an email are not clearly permitted** — and a "Buy on Amazon" button is both. The safe rule, matching the follow page's promise: **no Amazon links, no Amazon prices, no Amazon images or logos, no "Amazon" buttons in any email.** Our own verdicts, our own price lines and non-Amazon store prices (the only kind `price-check.json` holds) are fine.
* **Printable lead magnets** (the checklist in §3.1) must carry **no Amazon links or marks**, because a printout is "printed material". Make them Blogger pages with print styling, not PDFs, and keep Amazon buttons off them.

---

## 3. Lead magnets and retention mechanics

### What the benchmarks say (all approximate; methods differ)

| Metric | Figure | Source |
|---|---|---|
| Average newsletter open rate | 43.46% (2025 data); click rate 2.09%; click-to-open 6.81% | MailerLite benchmarks, published Dec 2025 [vendor] |
| Median open / click, Jul–Sep 2026 | 42.7% / 2.0% | Bloomreach benchmarks [vendor] |
| Open rate caveat | Apple Mail Privacy Protection preloads images and counts "opens"; **click rate is the reliable engagement measure** | MailerLite [vendor]; Stripo research [vendor] |
| Welcome / confirmation email open rate | 51% (Klaviyo 2025) to 83.63% (GetResponse); roughly 2× a normal newsletter within the same dataset | Klaviyo, GetResponse [vendor] |
| Signup popup conversion | Average 2.1% of displays (1.24 bn displays; 3–5% "good") | Omnisend 2025 [vendor] |
| Signup popup median | 0.83% of displays; popups with an offer 1.46% vs 0.75% without; visitors from organic search 0.74% | Popupsmart 2026, 28,674 campaigns [vendor] |
| Inline opt-in forms | "roughly 2–3%" | 3rd-party guides, no dataset |
| Repeat visits share | 53% of visits are repeat visits (cross-industry, retail-leaning) | Contentsquare 2026 Digital Experience Benchmark [vendor] |
| Reader return rate | 14% of average visitors return; only 8% of those who saw one page on the first visit | Chartbeat playbook "Winning over new readers" [vendor, undated] |

No source gives a returning-visitor benchmark for small review or deal blogs. The Chartbeat finding is the useful one: **a reader who sees a second page is far likelier to return.** Every mechanic below is built to get the second page view or the email address on the first visit.

**Estimate for us:** about 1,500 views a month now. At a 1–2% inline sign-up rate that is 15–30 sign-ups a month before traffic grows. The 90-day targets in §7 assume Pinterest and search keep growing as the October plan expects.

### 3.1 Lead magnets that fit the brand (ranked)

1. **The Saturday "Buy or Wait" list (the newsletter itself).** It is a utility, not a newsletter about us: "which of the things I want to buy should I buy now?" It reuses `price-check.json` verdict changes. **[Session]**
2. **"The 10-minute fake-deal check" printable** (`/p/fake-deal-checklist.html`), adapted from the 2026-11-20 fake-deal guide: 10 tick-box checks (price history at two non-Amazon stores, exact model number, seller, return window, recall check, "list price" sanity, coupon stacking, refurbished versus new, warranty, our price line). Print CSS (`@media print`: hide the Blogger chrome, one page, black on white). **No Amazon links or marks** (§2). Delivered by Kit's confirmation email and linked from the digest. **[Session]**
3. **Cost-per-year calculator** (`/p/cost-per-year.html`): inputs: price paid, years of life, watts and hours a day (optional), $/kWh (pre-filled with the EIA US average residential rate, dated), consumables per year (filters, pads, bags), and a second product for side-by-side. Output: cost per year and per month, and the break-even year. Plain inline JavaScript, which Blogger pages allow. No Amazon prices: the user types the price. It links to the humidifier, heating-cost and SAD-lamp guides, which already do these sums. A tool people come back to, and a natural thing to link from Reddit or Quora answers (October plan's channel rules). **[Session]**
4. **Recall alerts** for things we recommend: when a CPSC recall hits a product or brand on Price Check, it goes in the next digest. If the recall is serious (fire, burn), a short extra email the same week, which stays within the "two a week" promise. **[Session]** drafts; **[Owner]** sends.
5. **Seasonal one-pagers** (later): "Winter car kit checklist" and "Return-window cheat sheet: post-holiday 2026–27" (big US retailers' extended holiday return deadlines, dated, sourced). Same printable rules. **[Session]**

### 3.2 Mechanics that bring people back

* **A fixed day and name.** "Saturday Buy or Wait" every Saturday at 9:00 a.m. New York time. Predictability is the habit.
* **A "What changed" log.** Each guide gets a dated update log at the top ("Dec 12: verdict changed from wait to buy; Ninja recall added"). A new `/p/whats-new.html` page lists every change site-wide, newest first. It is the digest's raw material, and it gives a returning visitor a reason to check. **[Session]** (generated from git history plus `price-check.json` `checked` dates)
* **Visible next step on every page** (the second page view): "Before you buy: check the price line → Price Check #model" and "Is it recalled? → Recall Check" boxes already exist in places; make them standard in the template right after the verdict. **[Session]**
* **Monthly reader vote: "What should we check next?"** Four candidates from `daily/queue.json`, run as a **Google Form** embedded by iframe (free; works on Blogger; no account needed to vote). Results and the winner announced in the digest; the winner is published within 2 weeks with "You voted for this" at the top. **[Session]** builds the page block and digest text; **[Owner]** creates the Form in their Google account (5 minutes) and pastes the embed URL.
* **Toon as a serial.** Each Toon episode ends with "Next Saturday: Grandma June meets …", and the digest carries the episode still and link. A serial with a date is a return mechanic in its own right. **[Session]**
* **Reply-to-email questions.** Every digest ends: "Hit reply and ask us anything about something you're about to buy. We answer one reader question in each Saturday list (first name only, with permission)." Replies also help deliverability. **[Owner]** reads replies (Kit inbox → owner's Gmail); **[Session]** drafts answers from what the owner forwards or commits to `daily/reader-questions.md`.

### 3.3 Comments

* **Use Blogger's native comments,** with moderation on and comments open to anyone (name/URL or Google), plus Blogger's spam filter. **[Owner]**: Settings → Comments.
* **Not Disqus:** its free Basic plan puts an ad unit above the comments [official Disqus help, undated]. Ads under a review that promises no sponsored placement undercut the trust page; ad-free Plus is free only for "small, non-commercial" sites, which an affiliate site is not.
* **Seed one question per post** in the closing box, specific enough to answer in a line: "Which room is it for, and how big? Tell us in the comments and we'll say which model fits." **[Session]** adds a `<!-- WRITE: comment prompt -->` slot to `daily/template-00-easy.html`.
* **Answer within 48 hours**, and fold good questions into the post's FAQ with "Reader question (Dec 2026)". Answered questions on the page are a trust signal (§5) and give the commenter a reason to come back. **[Owner]** answers, or forwards to a session to draft.

---

## 4. Concrete specs

### 4.1 Inline signup box (replaces the email *button* in `follow_block()`; also on the follow page and in the sidebar gadget)

Copy (final):

> **THE SATURDAY BUY-OR-WAIT LIST**
> ### Know when to buy, and when to wait
> One short email every Saturday: the price lines that moved on Price Check, new recalls in the things we cover, and the week's new guides. Free. No affiliate links in the email. Unsubscribe in one click.
> `[ your@email.com ]` **[ Send me Saturday's list ]**
> Confirm your address and we'll send the printable 10-minute fake-deal checklist right away. We use Kit to send the list; your address is never sold or shared. [Privacy policy](/p/privacy-cookie-policy.html)

Markup pattern (Kit's raw HTML embed; **copy the exact `action` URL and field names from Kit's "HTML" embed option**, the values below are placeholders):

```html
<form class="vp-signup" action="https://app.kit.com/forms/FORM_ID/subscriptions" method="post" target="_blank"
      style="display:flex;flex-wrap:wrap;gap:8px;margin:.6em 0;">
  <label for="vp-email" style="position:absolute;left:-9999px;">Email address</label>
  <input id="vp-email" type="email" name="email_address" required placeholder="your@email.com" autocomplete="email"
         style="flex:1 1 220px;min-width:0;font-size:16px;padding:11px 12px;border:2px solid #1B2A41;border-radius:9px;">
  <button type="submit" style="font-weight:700;font-size:15px;padding:11px 16px;border:0;border-radius:9px;background:#1E8E5A;color:#fff;">Send me Saturday's list</button>
</form>
```

* `font-size:16px` stops iOS zooming into the field. `target="_blank"` keeps the guide open behind Kit's "check your email" page.
* Implementation **[Session]:** change `FOLLOW["email"]` to hold the form action URL. When it is set, `follow_block()` puts the form above the existing buttons (Blogger, RSS, YouTube stay as secondary links). Rebuild and republish all posts (`--posts-only`), the follow page and the sidebar gadget. Test once in the Blogger post editor's HTML view: Blogger keeps `<form>` in post HTML, but confirm it isn't stripped.
* **Placement:** (a) after the verdict box near the top of each guide, a slim one-line version ("Get the Saturday buy-or-wait list → [email] [Send]"); (b) the full box at the end (existing `#follow`); (c) sidebar gadget; (d) Price Check and Recall Check pages, under the intro: "Get these changes by email every Saturday". **No popups** in the first 90 days: Popupsmart's data puts organic-search visitors at 0.74% on popups, and Google's intrusive-interstitial guidance makes full-screen mobile popups a search risk.
* **Kit settings [Owner]:** one form named "Saturday list — site"; "Auto-confirm new subscribers" **off** (double opt-in); confirmation email subject "Confirm, and here's your fake-deal checklist"; the button links to `/p/fake-deal-checklist.html`; after confirmation, redirect to `/p/follow-verdict-picks.html#thanks`.

### 4.2 Confirmation and welcome copy (Kit "incentive email", free plan)

Subject: **Confirm, and here's your fake-deal checklist**

> Hi — one click to confirm you want the Saturday Buy-or-Wait list from Verdict Picks:
> **[Yes, send me Saturday's list]**
> After you confirm, the printable 10-minute fake-deal checklist is here: acts39.blogspot.com/p/fake-deal-checklist.html
> What to expect: one email on Saturday mornings (US Eastern). Our buy-or-wait calls that changed, recalls in the things we cover, new guides, and one reader question answered. No affiliate links in the email; the guides mark theirs.
> If you didn't ask for this, ignore this email and you won't hear from us.
> — Prof. H, Verdict Picks

Kit's free plan has no automated sequences, so there is no separate welcome email. The first Saturday issue to a new subscriber opens with a one-line "New here? Start with these three guides" block, which the session adds when the subscriber count grew that week.

### 4.3 The Saturday digest format

* **Send:** Saturday 9:00 a.m. America/New_York, scheduled in Kit. **Build:** Friday by a session, from `brand/price-check.json` (entries whose `verdict` or `checked` changed in the last 7 days, from git), the Recall Check data (recalls added this week in our categories), new posts in `posts/` this week, `shorts/youtube-ids.json` (this week's Toon), and `daily/reader-questions.md`.
* **Subject pattern:** `Buy or wait: [biggest change] + [N] new recalls` — e.g. "Buy or wait: KitchenAid now a buy + 2 new recalls". At most 60 characters; no "SALE", no all caps, no fake urgency. **Preheader:** the one-line verdict of the top item.
* **Body (plain, one column, about 250–400 words, one image at most — the Toon still, our own art):**
  1. **This week's one call** — 2 sentences: the single most useful change, with the link to the Price Check anchor.
  2. **Price lines that moved** (max 5) — `Product (exact model) — BUY / OK / WAIT — our good price: under $X — seen at [non-Amazon store], [date]` → link to the guide. Never an Amazon price.
  3. **New recalls in things we cover** (max 5) — `Brand model — hazard in 6 words — CPSC notice` + "how to check your model number" → Recall Check.
  4. **New this week** — 2–5 guides, title + the guide's first sentence + link.
  5. **Grandma June this week** — Toon still + one line + link to the Toon page / YouTube.
  6. **Reader question** — one Q and a 3–5 sentence answer, with a link.
  7. **This month's vote** (first Saturday of the month) — link to the Google Form; result in the next issue.
  8. **Footer** — "You're getting this because you signed up at acts39.blogspot.com." Unsubscribe; postal address; "This email has no affiliate links. Our guides do, and they're marked: as an Amazon Associate we earn from qualifying purchases." (The disclosure text is fine in email; it uses no Amazon logo or link.)
* **UTM tags on every link** (`?utm_source=kit&utm_medium=email&utm_campaign=bow-2026-12-19`), so GA4 shows what each issue sends.
* **Rules for the builder script:** no `amazon.`/`amzn.` URLs anywhere in the output (fail the build if found), no Amazon images, all links on `acts39.blogspot.com`, `cpsc.gov`, `youtube.com` or a non-Amazon store already in `brand/stores.json`.
* **Archive:** each sent issue also goes up as a post-free static page section on `/p/buy-or-wait.html` (newest first, last 8 issues), so people can sample before subscribing and search engines see a living page. **[Session]**

### 4.4 Follow page restructure (`/p/follow-verdict-picks.html`) **[Session]**

1. Headline: "Get Saturday's buy-or-wait list" + the full form (4.1) + a sample: the latest issue's "one call" and a link to `/p/buy-or-wait.html`.
2. `#thanks` anchor block: "Check your inbox (and Promotions or Spam) for the confirmation email. While you wait: [fake-deal checklist] [Price Check] [this month's vote]."
3. Other ways to follow, in order: Google favorites (§6), Pinterest, YouTube, Follow on Blogger, the feed. **Delete the Chrome Follow sentence.**
4. "What we will never do" (keep as is).

---

## 5. Trust signals that turn a first visit into a follow

Research on this is thin and mixed:
* A University of Illinois (Gies) study found affiliate content **with** disclosure drew more engagement than without, and viewers found a reviewer **more credible** when he disclosed his affiliate membership [news release 2026-06-03].
* Other experiments found sponsorship disclosures can **lower** trust, and that "I got it free" disclosures hurt less than "I'm paid" [UGA Grady, undated].
* More than 70% of shoppers have suspected a review was fake or AI-generated [Kinsta survey via Newsweek, 2026, vendor].
* Review sites rank just behind marketplace reviews in stated trust (90.9% vs 93.3%) [Levanta survey, Nov 2025, vendor].
* No study tests "how we test" pages directly; Google's reviews guidance (October plan, §1) is the strongest official signal.

The practical reading: be specific about what we did and did not do, show the dates, and show readers being answered. In priority order:

1. **"How we checked this" box near the top of every guide** (3 lines): sources read (with counts: "41 owner reviews at Walmart, Best Buy and the maker's store; 3 lab tests"), what we did **not** do ("we have not used this model ourselves"), and the date last checked. About and How We Rank already say this in general; the box puts it where the decision happens. **[Session]** (template slot)
2. **Dated update log** at the top of each guide and the site-wide `/p/whats-new.html` (§3.2). **[Session]**
3. **Reader questions answered** in the FAQ, marked "Reader question, Dec 2026". **[Session]** after the **[Owner]** forwards them.
4. **"Where we were wrong" section** on `/p/whats-new.html`: corrections, kept visible, never silently fixed. **[Session]**
5. **A real face and name for Prof. H.** Still open from the October plan (§4, item 5); the About page names Prof. H but shows no photo. **[Owner]** supplies a photo or decides against it.
6. **The "no Amazon links in email" promise and the "Brands can't buy a ranking" line** repeated next to the signup form. Promises made at the moment of asking are the ones people read.

---

## 6. Community and distribution (extends the October channel table; does not repeat it)

| Channel | Status / rule (dated) | What we do | Who |
|---|---|---|---|
| **Google favorites / preferred sources** | Readers can add a site as a favourite source; it then shows with a "Favorite" badge in Top Stories and as a supporting link in AI Mode/AI Overviews. Deeplink: `https://www.google.com/preferences/favorites?q=acts39.blogspot.com`; JS button `<script async src="https://news.google.com/swg/js/v1/publisher.js"></script>` + `<div google-favorites-btn></div>`. Domain- and subdomain-level sites are eligible [official Search Central "preferred sources" page, undated, read 2026-12-05]. Embeddable button released 2026-08-20 [TechCrunch]. Earlier "preferred sources" and Discover follows became "Favorites" [3rd: 9to5Google] | Plain-link button on the follow page and in the closing box: "Add Verdict Picks to your Google favorites". Low value for a non-news site (we rarely appear in Top Stories), but it costs nothing. **First, [Owner] searches the favorites tool for acts39.blogspot.com to confirm the site is listed.** | [Session] / [Owner] check |
| **Google Discover follow** | Signed-in users can follow publishers in Discover (Google, Sept 2025) [official blog]; publisher profiles are "lightly documented" [3rd: Search Engine Land] | Nothing to build. Discover eligibility needs a hosted 1200-px image, not our data-URI cover (October plan); revisit with a custom domain | — |
| **Blogger Followers / reading list** | Still documented; following shows the follower's Google profile **publicly** [official Blogger help, undated] | Keep the follow link (exists). Don't add the Followers gadget: a public "3 followers" count is negative social proof | — |
| **Web push** | Needs service-worker files on the site root; OneSignal says it stopped supporting **new** Blogger apps [official OneSignal docs, undated]. Blogger workarounds (WonderPush) run subscriptions on a third-party subdomain such as `yoursite.by.wonderpush.com` [official WonderPush doc, 2025-08-01] | **Skip.** Low trust (a foreign domain asks for permission), the prompt counts as an interstitial, and email does the job | — |
| **Pinterest** | Already auto-pins from RSS | Add 2 evergreen Pins pointing to `/p/fake-deal-checklist.html` and `/p/cost-per-year.html` (checklists and calculators are what people save); each says "Free printable" / "Free calculator". One Pin to `/p/buy-or-wait.html` | [Session] designs; [Owner] approves |
| **YouTube Shorts → blog** | Links in Shorts descriptions and comments are not clickable [official YouTube help 13748639]; one **Related video** link per Short can point to another video on the channel [official 14075157]; channel profile can show up to 14 links [official] | (1) Every Short's Related video → the Season long-form, whose **description links are clickable**: first line = the guide URL, second = the Saturday list `/p/follow-verdict-picks.html`. (2) Channel links: Verdict Picks home, Saturday list, Price Check, Toon. (3) Last 1.5 s of each Short: on-screen "acts39.blogspot.com — free Saturday buy-or-wait list". **Show the full blogspot address, never "search Verdict Picks"**: verdictpicks.com is someone else's Amazon-deals site (`daily/strategy-2026-10-29.md` §4). (4) The pinned comment adds the follow page URL | [Session] builds the end card and descriptions; [Owner] Studio-only items via `daily/chrome-tasks.md` |
| **Reddit** | r/BuyItForLife's wiki: "not a place to advertise your business" [mirror of the live wiki, undated]; sitewide rules leave links to each subreddit | October routine stands. New: the calculator and the recall lookup are tools, not posts. Mention them only when someone asks "how much does X cost to run" or "is my X recalled", where the subreddit allows links, saying it's our page | [Owner] |
| **Facebook groups** | Group admins set the rules; Meta tested link limits for professional profiles and Pages (Dec 2025, status unknown) [3rd] | Defer until the list exists; then at most one "free printable" share a week in 2–3 groups that allow links | [Owner] |
| **Nextdoor** | Self-promotion is for Business Pages; personal accounts represent you as a neighbour; groups set their own rules; community posts once a week [official Nextdoor blog, undated] | **Skip.** No local angle, and an affiliate site is a business | — |
| **Threads** | Meta says link posts are not downranked, but users rarely engage with them; Mosseri: "we don't place much value on [link clicks]" [3rd: SocialMediaToday 2025]; replies drive reach [3rd analysis, Mar 2026] | 3 posts a week, no link in the post: a Toon panel or one price fact, the link in the first reply | [Session] drafts in the promo kit; [Owner] posts |
| **Quora** | Affiliate links banned (October plan) | Answer cost questions with the calculator link (not affiliate) | [Owner] |

**Realistic for a small team:** the owner has about 20–30 minutes a day. The plan spends it on (a) approving the Friday digest, (b) answering comments and replies, (c) the existing indexing and pin routine. Social posting beyond Threads and occasional Reddit is optional.

---

## 7. The 90-day plan (2026-12-07 → 2027-03-06)

### Weeks 1–2 (Dec 7–20): open the list

| # | Action | Who | Spec |
|---|---|---|---|
| 1 | Sign up for **Kit (free)**. Sender name "Prof. H at Verdict Picks", reply-to the owner's Gmail, postal address (P.O. box or mail service). Create the form "Saturday list — site" with double opt-in **on** and the 4.2 confirmation copy; turn on Free Recommendations. Send the session the form's **HTML embed `action` URL** (public, not a secret) | [Owner] | 30 min |
| 2 | **GA4:** create a property and paste the `G-` ID in Blogger → Settings → Google Analytics Measurement ID (native support [official Blogger help 7039627]) | [Owner] | 10 min |
| 3 | **Blogger comments:** on, anyone can comment, moderation on | [Owner] | 2 min |
| 4 | Build `/p/fake-deal-checklist.html` (printable, no Amazon links or marks) and the signup box in `follow_block()`, the follow page (4.4, Chrome line removed), the sidebar gadget, and Price Check/Recall Check; rebuild and republish all posts | [Session] | after #1 |
| 5 | Write `scripts/build_digest.py`: reads the sources in 4.3, writes `daily/digest/YYYY-MM-DD.html` plus a subject and preheader, and fails on any Amazon URL. Optional `--kit-draft`, which creates a draft broadcast through `POST https://api.kit.com/v4/broadcasts` with `send_at: null` if `KIT_API_KEY` is set (test once; on 403, fall back to paste) | [Session] | — |
| 6 | **Optional:** create a Kit API key and store it as `KIT_API_KEY` where sessions read secrets (never in the repo). api.kit.com may need adding to the environment's allowed hosts | [Owner] | 10 min |
| 7 | **First issue Sat Dec 19:** "Buy or wait: last-chance holiday calls + return windows" | [Session] builds Fri; [Owner] schedules | 5 min |

### Weeks 3–6 (Dec 21 – Jan 17): reasons to return

| # | Action | Who |
|---|---|---|
| 8 | `/p/cost-per-year.html` calculator (3.1 #3), linked from the heating, humidifier and SAD-lamp guides and from each related Price Check entry | [Session] |
| 9 | `/p/whats-new.html` (update log plus a "Where we were wrong" section) and a dated update log at the top of each guide, generated on rebuild | [Session] |
| 10 | Template slots in `daily/template-00-easy.html`: "How we checked this" box, slim signup after the verdict, a comment question, "Reader question" FAQ marker | [Session] |
| 11 | First monthly vote: [Owner] creates a Google Form (4 options from the queue); [Session] embeds it on `/p/buy-or-wait.html` and in the Jan 2 issue | both |
| 12 | Toon serial hook: each episode ends with "Next Saturday …"; YouTube end card and description lines (§6); Related video on every Short → Season video | [Session]; [Owner] Studio items |
| 13 | Pinterest: 3 evergreen Pins (checklist, calculator, buy-or-wait archive) | [Session] designs; [Owner] approves |
| 14 | "Return-window cheat sheet: post-holiday" printable (Dec 26 publish), promoted in the Dec 26 issue | [Session] |

### Weeks 7–13 (Jan 18 – Mar 6): community loop

| # | Action | Who |
|---|---|---|
| 15 | Publish the vote winner within 14 days with "You voted for this" at the top; announce the next vote in the same issue | [Session] |
| 16 | One reader question answered in each issue and folded into the guide's FAQ | [Owner] forwards; [Session] drafts |
| 17 | Recall alert rule: a serious CPSC recall on a Price Check product → a short extra email that week (max 2 emails/week) | [Session] drafts; [Owner] sends |
| 18 | Month-2 review: if the inline form converts under 0.8% of GA4 users, test the box copy (headline B: "Don't overpay for the things you're about to buy") and placement (move the slim box higher), one change at a time for 2 weeks each | [Session] analyses the numbers the [Owner] exports |
| 19 | Threads 3×/week from the promo kit; Reddit/Quora answers that use the calculator, where allowed | [Owner] |
| 20 | At about 1,000 subscribers or by March: decide on Kit Creator ($33/mo) for a 3-email welcome sequence and per-recall automation; decide on the custom domain (October plan) **before** the list grows, so the domain is in every email from the start | [Owner] |

### Success metrics (judged at day 30 = Jan 5, day 60 = Feb 4, day 90 = Mar 6)

| Metric | Source | Day 30 | Day 60 | Day 90 |
|---|---|---|---|---|
| Confirmed subscribers | Kit | 25 | 75 | 150 (stretch 250) |
| Confirmation rate (confirmed ÷ sign-ups) | Kit | ≥ 70% | ≥ 70% | ≥ 75% |
| Sign-up rate (sign-ups ÷ GA4 users on posts) | Kit + GA4 | baseline | ≥ 1% | ≥ 1.5% |
| Digest click rate (unique clicks ÷ delivered) | Kit | ≥ 8% | ≥ 8% | ≥ 8% (benchmark average about 2%; a small opted-in list should beat it by a lot) |
| Unsubscribes per issue | Kit | < 1.5% | < 1% | < 1% |
| Returning users ÷ all users (28 days) | GA4 | baseline | ≥ 12% | ≥ 18% (Chartbeat's average 14% is the reference) |
| Pages per session | GA4 | baseline | +15% | +25% |
| Sessions from email (utm_source=kit) | GA4 | — | ≥ 60/mo | ≥ 150/mo |
| Sessions from youtube.com | GA4 | baseline | ≥ 30/mo | ≥ 60/mo |
| Reader comments or questions | Blogger + replies | 3 | 10 | 25 total |
| Monthly vote responses | Google Forms | — | 10 | 25 |

**Stop or change course if:** confirmations stay under 50% (the confirmation email is landing in spam: check the sender address and Kit's domain authentication), or click rate stays under 3% for 4 issues (the digest is not useful: cut it to "the one call + recalls").

---

## 8. What the owner must sign up for or do (accounts only)

1. **Kit** (free plan) — the list, form, confirmation email; postal address for the footer; optional API key.
2. **Google Analytics 4** property — Measurement ID pasted in Blogger.
3. **Google Forms** (existing Google account) — one form a month for the vote.
4. Blogger settings: comments on, with moderation.
5. Already-held accounts used more: YouTube Studio (Related video, channel links, pinned comments), Pinterest (approve 3 evergreen Pins), Threads (3 posts a week, optional).

Nothing in this plan needs paid software in the first 90 days.

## Hard limits (unchanged from the October plan, plus)

* No Amazon links, prices, images, ratings or logos in any email or printable.
* No purchased lists, no list swaps, no contests that require sign-up to enter.
* No popups or web-push prompts in the first 90 days.
* Sessions never send email: they build drafts; the owner schedules every send.
* Never store `KIT_API_KEY` or the owner's address in the repo.

## Sources (read 2026-12-05 unless dated)

* Kit Free plan help article (2026-09-23): https://intercom.help/convertkit/en/articles/16627071-the-kit-free-plan
* Kit plans page: https://kit.com/plans
* Kit RSS on paid plans only: https://help.kit.com/en/articles/5208663-switching-from-feedburner-rss-to-kit
* Kit affiliate marketing policy: https://help.kit.com/en/articles/4881296-what-type-of-affiliate-marketing-is-and-isn-t-allowed-at-kit ; AUP: https://help.kit.com/en/articles/3038130-acceptable-use-policy
* Kit incentive email / double opt-in: https://help.kit.com/en/articles/2502655-the-incentive-email ; embedding forms: https://help.kit.com/en/articles/4009572-form-embedding-basics
* Kit API v4 create broadcast: https://developers.kit.com/api-reference/broadcasts/create-a-broadcast
* MailerLite pricing: https://www.mailerlite.com/pricing ; 2026 free-plan change [3rd]: https://blog.groupmail.io/mailerlite-free-plan-limits/ ; prohibited content: https://www.mailerlite.com/help/is-there-any-content-that-mailerlite-doesn-t-allow
* Buttondown pricing: https://buttondown.com/pricing
* beehiiv pricing: https://www.beehiiv.com/pricing ; 2026 plans (2026-10-01): https://www.beehiiv.com/blog/beehiiv-pricing-2026 ; embed forms: https://www.beehiiv.com/support/article/12977090590487-creating-an-embedded-subscribe-form ; RSS to Send: https://product.beehiiv.com/p/really-simple-sending-rss
* Substack embed [vendor]: https://supascribe.com/guides/substack-subscribe-form-embed ; affiliate links [3rd]: https://substackcourse.com/does-substack-allow-affiliate-marketing-links
* follow.it reviews [3rd]: https://www.readless.app/blog/blogtrottr-vs-feedrabbit-vs-follow-it-2026 ; https://tidbits.com/2024/08/22/comparing-blogtrottr-feedrabbit-and-follow-it-for-receiving-rss-feeds-in-email/
* Amazon Associates Program Policies (updated 2026-04-14): https://affiliate-program.amazon.com/help/operating/policies
* MailerLite benchmarks [vendor, Dec 2025]: https://www.mailerlite.com/blog/email-marketing-benchmarks ; Bloomreach [vendor, Q3 2026]: https://www.bloomreach.com/en/marketing-benchmarks ; welcome emails [vendor]: https://research.stripo.email/welcome-email-open-rates
* Omnisend popups [vendor]: https://omnisend.com/blog/email-popup-statistics/ ; Popupsmart [vendor, 2026]: https://popupsmart.com/our-data
* Contentsquare 2026 [vendor]: https://contentsquare.com/blog/digital-experience-benchmark-statistics-2026/ ; Chartbeat [vendor]: https://lp.chartbeat.com/hubfs/_Resource%20Library/Playbooks/Chartbeat-Playbook-Winning-Over-New-Readers.pdf
* Google preferred sources / favorites: https://developers.google.com/search/docs/appearance/preferred-sources ; button launch (2026-08-20): https://techcrunch.com/2026/08/20/google-gives-publishers-a-new-way-to-fight-ai-driven-traffic-losses/ ; Discover follow (Sept 2025): https://blog.google/products/search/discover-updates-september-2025/
* Chrome Follow removed (2025-11-20) [3rd]: https://www.seroundtable.com/google-discover-drops-follow-feature-40463.html
* Blogger followers: https://support.google.com/blogger/answer/99761 ; Blogger + GA4: https://support.google.com/blogger/answer/7039627
* OneSignal web push FAQ / deprecation: https://documentation.onesignal.com/docs/web-push-setup-faq , https://documentation.onesignal.com/docs/weebly ; WonderPush on Blogger (2025-08-01): https://docs.wonderpush.com/docs/web-push-notifications-blogger
* Disqus subscription plans and ads: https://help.disqus.com/articles/1717307-subscription-payments-faq
* YouTube links in Shorts: https://support.google.com/youtube/answer/13748639 ; related video: https://support.google.com/youtube/answer/14075157
* Nextdoor self-promotion policy: https://blog.nextdoor.com/self-promotion-update ; r/BuyItForLife wiki (mirror): https://axebps-redlib.hf.space/r/BuyItForLife/wiki/3rdparty
* Threads links [3rd]: https://www.socialmediatoday.com/news/meta-says-link-posts-ranked-properly-threads-reach/750126/ ; https://www.sendible.com/insights/threads-algorithm
* Disclosure and trust: https://giesbusiness.illinois.edu/news/2026/06/03/do-ftc-affiliate-disclosures-activate-persuasion-knowledge-and-build-credibility-on-youtube ; https://grady.uga.edu/research/effects-of-different-sponsorship-disclosure-message-types-on-consumers-trust-and-attitudes ; Levanta [vendor, Nov 2025]: https://get.levanta.io/ai ; Newsweek on fake reviews: https://www.newsweek.com/online-shoppers-dont-trust-website-reviews-12502653
