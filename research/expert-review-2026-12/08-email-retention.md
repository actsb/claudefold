# 08 · Email list and retention review (2026-12-05)

Reviewer role: email newsletter and audience retention. Scope: `research/readership-growth-2026-12.md` (the plan; Kit free
plan), `scripts/build_digest.py` and its sample `daily/digest/2026-12-05.html` / `.txt`, `brand/pages/follow.html` (live:
https://acts39.blogspot.com/p/follow-verdict-picks.html, read 2026-12-05, same text as the repo file), plus the files they
touch (`brand/gadgets/follow-sidebar.html`, `brand/pages/privacy-policy.html`, `scripts/assemble_post.py` `follow_block()`).
Nothing was edited except this report. The improved builder was written and run **in the session scratchpad only**,
against the repo's own data, to check that the code below works.

## Top findings

| # | Severity | Finding | Where |
|---|---|---|---|
| 1 | **BLOCKER** | The sample digest's "Price lines that moved" lists five entries that did **not** move, misses all three real verdict changes this week, and labels every link "The guide" while all five go to the Price Check page | `scripts/build_digest.py:27,29,34,44` |
| 2 | **BLOCKER (before the form goes live)** | The live privacy policy says "We do not collect email addresses unless you write to us." That becomes false the moment the Kit form is on the site | `brand/pages/privacy-policy.html:25`, live `/p/privacy-cookie-policy.html` |
| 3 | MAJOR | The "one call" is the newest free-text changelog line pasted in full: 103 words, five products, a recall count. It is not one call | `build_digest.py:32,39`; sample `.txt:8` |
| 4 | MAJOR | The email footer names Amazon ("as an Amazon Associate…"), against the plan's own "no Amazon branding in email" rule. The guard checks only URLs, so a name like "Amazon Echo Dot Max" would also get through | `build_digest.py:63,65` |
| 5 | MAJOR | Deliverability: the plan sends from the owner's Gmail through Kit. Kit says a Gmail address can't be a verified domain, and that without one "more of your emails land in spam" | plan §7 #1; Kit help 2502558 |
| 6 | MAJOR | The follow page, the follow box and the sidebar link to **@ubuntu29** ("UBunTu 노을", the Noeul clips). The digest, the Toon and the About page JSON-LD use **@profhlab** (Prof H Lab) | `follow.html:11,29`, `assemble_post.py:368`, `follow-sidebar.html:7` |
| 7 | MAJOR | The sidebar gadget says "One or two **tested** guides a week". That is a false testing claim (brief hard rule). It is not live yet, but it goes live with the email button | `brand/gadgets/follow-sidebar.html:4` |
| 8 | MAJOR | Timing: the builder says "Friday", but the weekly Price Check and Recall Check refresh commits on **Saturday** at about 10:00 UTC (`a41a23a` 09:58, `8c91f1a` 10:00). A Friday build misses that week's re-checked calls | `build_digest.py:2`, `daily/README.md:121` |
| 9 | MAJOR | The follow page promises the email will carry "the first paragraph of each new guide" and never "anything that is not a guide". The digest sends titles only, and recall alerts are planned | `follow.html:16,33` |
| 10 | MINOR | The preheader is cut mid-word ("…20% sitew"), repeats the subject's product name and runs to 120 characters | `build_digest.py:36`; sample `.txt:2` |

The plan's key claims check out against the official pages (§1). Two small corrections: MailerLite Free has **1** signup form, not 3, and one Kit quote is attributed to the wrong article.

---

## 1. Plan claims checked against official pages (read 2026-12-05)

| Plan claim | Official source (page date) | Verdict |
|---|---|---|
| Kit Free: up to 10,000 subscribers, unlimited forms, API, no RSS, no sequences | Kit Free plan help article (2026-09-23): "Up to 10,000 email subscribers", "Unlimited forms and landing pages", "Unlimited email broadcasts", "API access", "Free and Smart Recommendations"; paid only: "Email sequences", "Rules and RSS campaigns". kit.com/plans: "API documentation" Yes, "RSS Campaigns" No, "Automated email sequences" No. https://intercom.help/convertkit/en/articles/16627071-the-kit-free-plan , https://kit.com/plans | **Correct** |
| Creator $33/mo, $390/yr at 1,000 subscribers | kit.com/plans: "$33/mo", "$390 billed annually" | **Correct** |
| Kit raw HTML form works without a server | "Form embedding basics" (2026-08-09): HTML option = "the raw HTML version of your Form's code". It does not sync: re-paste the code after any change in Kit. https://intercom.help/convertkit/en/articles/4009572-form-embedding-basics | **Correct.** Add the no-sync caveat to the plan |
| Kit affiliate policy: "We do not restrict the use of affiliate links in emails as long as they are properly marked and used responsibly" | This sentence is in the **Acceptable Use Policy** (2026-05-07), not in article 4881296. The AUP also lists "CPA affiliate type sites or similar affiliate type of sites" as inappropriate use. Article 4881296 (2026-06-29) asks for affiliate content that is "clearly labeled and sprinkled into your own content", about 20–30% of content. https://intercom.help/convertkit/en/articles/3038130-acceptable-use-policy , https://intercom.help/convertkit/en/articles/4881296-what-type-of-affiliate-marketing-is-and-isn-t-allowed-at-kit | **Quote correct, attribution wrong** (MINOR). The "affiliate type sites" line is one more reason to keep the email link-free and editorial, as planned |
| MailerLite lists affiliate marketing as prohibited | Help page lists "Affiliate marketing and multi-level marketing (MLMs)" as not permitted (page shows "Last time edited: Dec 6, 2023"). https://www.mailerlite.com/help/is-there-any-content-that-mailerlite-doesn-t-allow | **Correct** |
| MailerLite Free: 250 subscribers; 2,500 emails/month (3rd-party source); 3 active forms [3rd] | Official pricing page: "250 subscribers", "2,500 monthly emails", **1** signup form, no RSS campaigns. https://www.mailerlite.com/pricing | **Fix:** forms = 1, and cite the official page for 2,500 (MINOR) |
| CAN-SPAM: postal address, unsubscribe honoured within 10 business days; a P.O. box or private mailbox is acceptable | FTC compliance guide: "your valid physical postal address": a street address, "a post office box you've registered with the U.S. Postal Service", or a private mailbox registered with a commercial mail receiving agency; honour opt-outs "within 10 business days"; the opt-out must work for at least 30 days after sending; no fee, and nothing more than a reply email or "a single page on an Internet website". https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business | **Correct.** Add: the "identify as an advertisement" label is **not required** when the recipient gave "prior affirmative consent" (15 U.S.C. 7704(a)(5)(B), https://www.law.cornell.edu/uscode/text/15/7704). Double opt-in gives that, so don't put "ADVERTISEMENT" in the subject |
| "Kit requires an address in the footer" | Kit help "Troubleshooting HTML email templates" (2025-08-01): "all emails sent via Kit must include a physical address at which you can be reached". Templates use `{{ address }}`, and `{{ unsubscribe_link }}` or `{{ unsubscribe_url }}` (as an href). Kit also offers **its own address**, but "Kit will not monitor the mailing address on your behalf nor will Kit accept mail or packages for you" (help 2502494). https://intercom.help/convertkit/en/articles/2810454-troubleshooting-html-email-templates , https://help.kit.com/en/articles/2502494-alternatives-for-your-physical-address | **Correct.** Recommendation: use a USPS P.O. box or a CMRA mailbox, as the plan says. Kit's address can't receive mail, so it is a weaker fit for "an address at which you can be reached"; use it only as a stop-gap |
| Amazon allows Special Links in opted-in email; Trademark Guidelines bar Amazon Marks "in offline material or email" | Associates Program Policies, "Updated April 14, 2026": "You may include Special Links in emails, SMS and direct messaging…" if "solicited (i.e., opted into by the receiving customer)" and "you are the 'Sender'". Trademark Guidelines item 3: "You may not use or display the Marks … (iv) in offline material or email (e.g., in any printed material, mailing, SMS, MMS, attachment to email, or other document, or any oral solicitation)." "Amazon Marks" = "the marks we may make available to you as part of Program Content". https://affiliate-program.amazon.com/help/operating/policies | **Correct.** The definition is narrower than "the word Amazon". But the email has no Special Links, so no Associates disclosure is needed in it, and dropping the word costs nothing (finding 4) |
| Kit preview text | Kit help 4340430: "+ Add preview text" under the subject, "up to 150 characters". https://help.kit.com/en/articles/4340430-how-to-add-preview-text-to-your-emails | The builder's preheader must fit 150 characters, and the owner pastes it into that field. The HTML body doesn't need a hidden preheader span |
| Sender authentication (not in the plan) | Kit help 2502558 (undated): "A Gmail, Yahoo, or Outlook address won't work, since you can't verify a domain you don't own … Without a verified domain … more of your emails land in spam." DNS today: `_dmarc.gmail.com` = `p=none; sp=quarantine` (not rejected, but unaligned). https://intercom.help/convertkit/en/articles/2502558-using-a-verified-domain-for-email-sending | **Gap in the plan** (finding 5) |

---

## 2. Findings in detail, with fixes

### BLOCKER 1. "Price lines that moved" did not move; the real changes are missing; "The guide" links are mislabelled

* `build_digest.py:27` takes `pc["items"]` **in file order**, keeps those with `checked` in an 8-day window and slices `[:5]`. 34 entries were checked in the window. The first five in the file (Owala, Stanley, YETI, Bissell, AirTag) won. Bissell was only re-checked (Nov 28), and Owala's verdict did not change: the changelog of Dec 3 says "verdict stays buy".
* What actually changed since the file at the end of the previous Saturday (`git show 8c91f1a:brand/price-check.json` vs HEAD):
  * Fanttik X8 Apex **ok → buy**
  * AstroAI L7 **ok → wait**
  * AirTag 2 4-pack **buy → ok**
  * Hopkins SubZero good line **under $25 → under $15**
  * 24 new entries (smart glasses, CREAMi, humidifiers, SAD lamps)

  None of the three verdict changes is in the "moved" list.
* The subject is built from the first "buy" in that wrong list: "Buy or wait: Owala FreeSip 24 oz is a buy". It is true, but it isn't this week's news. The real headline is Fanttik.
* `build_digest.py:29` maps guide keys through `daily/queue.json` only. `owala`, `bissell` and `airtag` predate the queue, so `guide_url.get()` returns `None`. All five "The guide" links fall back to `/p/price-check.html` (sample `.html:6-10`). `scripts/price_check.py:44` already resolves guide keys through `site_index.publisher_posts()`, which knows all of them (checked: `owala` → `/2026/09/owala-freesip-review-2026.html`).
* Fix: the builder in §4. It diffs against git, ranks verdict changes first, resolves guides through `site_index`, and links each entry's `#pc-<key>` anchor (133 anchors are live on `/p/price-check.html`, including `id="pc-fanttik-x8-apex"`).

### BLOCKER 2. The privacy policy contradicts the list

`brand/pages/privacy-policy.html:25` (live): "We do not collect email addresses unless you write to us." Replace it before the form is published, and bump "Last updated" (line 3):

```html
<li>If you join the Saturday Buy-or-Wait email, we collect your email address (and nothing else) through our email provider, Kit (kit.com), which stores it and sends the email for us. We use it only to send that email and to reply to you. We never sell or share it. Every email has an unsubscribe link; you can also ask us to delete your address at profhlab@gmail.com. Kit records opens and clicks so we can see which links are useful; it does not share them with advertisers.</li>
```

Keep any existing sentence about people who write in by email. If Free Recommendations is turned on, add: "After you sign up, Kit may show other newsletters you can choose to join; you join them only if you click."

### MAJOR 3. The "one call" pastes the changelog. Is that good? No.

`call = (pc.get("changelog") or [""])[0]` (`build_digest.py:32`) produced 103 words naming five products, four stores, a recall count and four recall names (sample `.txt:8`). Problems:

1. It is not one call. A reader skimming on a phone gets no decision.
2. It duplicates the list below it, and the recall section, word for word.
3. `changelog[0]` is whatever entry was written last, in any style. Dec 4's entry is "four light therapy lamps added", which is not a call at all.
4. It carries housekeeping ("lines lowered", "Recall Check now lists 240 recalls").
5. It has no link to the specific product. The only link goes to the whole Price Check page.

Fix: write the call from the top-ranked **verdict change**, using that entry's own fields. The format is: name, new verdict (and the old one), the first sentence of `why`, our good price, one dated store fact, then two links: the guide and the `#pc-` anchor. The result for this week, from the builder in §4:

> **Fanttik X8 Apex: BUY NOW (was fair price).** Fanttik's own store is $20 below its Oct 26 price on Dec 5, 2026, and its holiday sale is reported to run through Dec 6 (TechWalls). Our good price: under $75; seen: $69.99 at fanttik.com (checked Dec 5).
> **Why, and which model to get** · Its price line

That is 45 words, one product, one action, sourced and dated, with no Amazon price. Keep the changelog for the Price Check page, where it belongs.

### MAJOR 4. Amazon in the email

`build_digest.py:63`: "…as an Amazon Associate we earn from qualifying purchases." The plan's §4.3 item 8 says this is fine, but the plan's own Verdict item 2 says "no Amazon branding". Trademark Guidelines 3(iv) is verbatim as the plan quotes it. The disclosure exists for pages that carry Special Links, and the email carries none, so the safest correct footer drops the name:

> You get this because you signed up at acts39.blogspot.com. This email has no affiliate links. Our guides do, and each guide says so where the links are.

The guard at `:65` (`amazon\.|amzn\.`) misses the bare word. `brand/price-check.json` already holds "Amazon Echo Dot Max (2025)", so the day that entry moves, the email would name Amazon. The new builder strips a leading "Amazon " from product names, fails on `\bamazon\b`, and *warns* the owner about Amazon device brands (Echo, Kindle, Ring…), because those may be needed to name a model.

### MAJOR 5. Sending from a Gmail address

Plan §7 #1: "Sender name 'Prof. H at Verdict Picks', reply-to the owner's Gmail". The plan's stop-rule ("check … Kit's domain authentication") assumes a domain the plan never gives Kit. Fix, in order of preference:

1. **[Owner]** The About page links profhlab.com, so the owner appears to control a domain. In Kit → Settings → Email → Verified domain, verify a **subdomain** such as `mail.profhlab.com`. Kit asks for 1 CNAME for SPF, 2 CNAMEs for DKIM and 1 TXT for DMARC. Verify first, then publish DMARC. Send from `saturday@profhlab.com` with the name "Prof. H at Verdict Picks", and reply-to the Gmail address.
2. If the owner prefers the custom domain from the October plan, buy it **now** and verify that instead. The plan's item 20 already says to decide "before the list grows".
3. Only as a stop-gap: send from the Gmail address. Expect Promotions or Spam placement. Add to the confirmation copy: "Not in your inbox? Check Promotions or Spam and drag it to Primary."

### MAJOR 6. Two YouTube channels

`@ubuntu29` resolves to "UBunTu 노을 - YouTube". `@profhlab` resolves to "Prof H Lab - YouTube", which hosts the Toon that the digest links (`youtube.com/shorts/…`) and is named in the About page JSON-LD `sameAs`. A reader who follows "YouTube" from the follow page lands on a different, Korean-titled channel. Fix: `assemble_post.py:368` `"youtube": "https://www.youtube.com/@profhlab"`; `follow-sidebar.html:7` the same; `follow.html:11,29` as in §5.3. If the Noeul clips matter, list them as a second line ("Noeul the Jindo's dog-gear clips: @ubuntu29"). Coordinate with the search/AI reviewer, whose plan (`research/search-ai-visibility-2026-12.md:132`) proposes renaming the channels.

### MAJOR 7. "tested" in the sidebar gadget

`brand/gadgets/follow-sidebar.html:4`: "One or two tested guides a week. No sale pitches." That breaks the brief's hard rule on test claims, and it also contradicts "a new guide most days" (`follow.html:3`). The gadget is not live (the live sidebar was checked), but the plan says to publish it with the form. Replacement copy is in §5.4.

### MAJOR 8. Build day

The weekly refresh that re-checks Price Check and rebuilds Recall Check commits on Saturday morning UTC. This week's Fanttik, AstroAI and SubZero changes all came from the Saturday commit `a41a23a`. A Friday build sends last week's calls. Fix: run `build_digest.py` as the **last step of the Saturday refresh**. That is about 5:00 a.m. New York, so the owner still schedules for 9:00 a.m. New York (14:00 UTC). Replace `daily/README.md:121` with:

```
* **Saturday "Buy or Wait" email (2026-12-05; research/readership-growth-2026-12.md).** Once the owner has a Kit form: as the last step of the Saturday weekly refresh (after Price Check and Recall Check are committed), run `python3 scripts/build_digest.py` and put `daily/digest/<Saturday>.txt` (subject, preview text, checklist) at the top of the report for the owner to paste into Kit and schedule for 9:00 a.m. New York. No Amazon links, names, prices or images in email: the builder fails on an Amazon URL or the word "Amazon". The footer (postal address, unsubscribe) comes from the Kit template; never put the owner's address in the repo.
```

(The current line also has a garbled phrase: "No Amazon links, names of Amazon prices or images".)

### MAJOR 9. Follow page promises the digest does not keep

* `follow.html:16`: "the first paragraph of each new guide with a link to it". The digest sends titles only, which keeps it short. Change the promise, not the digest (copy in §5.3).
* `follow.html:33`: "Sell or share your email address, or send anything that is not a guide." The Saturday list is not a guide, and the plan adds same-week recall alerts. New wording is in §5.3.

### MINOR

10. **Preheader** (`build_digest.py:36`): `top['why'][:90]` cuts mid-word ("sitew") and restates the product name already in the subject. New rule: what the subject doesn't say (the price fact and our line), then what else is inside, cut whole at 140 characters. This week: "$69.99 at fanttik.com; our good price is under $75. Inside: 27 more price lines, 4 new recalls, 3 new guides." (109 characters.)
11. **Subject truncation** (`:35`): `[:60]` cuts mid-word. The new builder drops words from the product name instead ("Rubbermaid Brilliance Leak-Proof is now a buy"), and appends "+ N recalls" only if it fits.
12. **Recalls section is static** (`:48`): this week there were four new recalls on Recall Check (HOMEAL and Easymake bed rails, Justforjoyful magnets, Sonew hair dryers), and the email showed none. The new builder diffs CPSC links against last week's page. It takes the hazard from the CPSC title ("Risk of serious injury or death from shock and electrocution") and **drops the "Sold at" line**, which on Recall Check often reads "Sold at Amazon.com".
13. **Length**: the sample is 420 words; the plan's target is 250–400. The new build is 395 words, and the `.txt` warns when a build goes over 400.
14. **Window** (`:23`): `sat - 8 days` with `>` gives 8 days, overlapping last week's issue. Use 7, with a git baseline at the end of the previous Saturday.
15. **Labels**: "OK" in the email vs "Fair price" on Price Check (`price_check.py:30`). Use the site's words: BUY NOW / FAIR PRICE / WAIT.
16. **Contrast**: link green `#1E8E5A` on white is about 4.2:1, under WCAG AA for 15–16 px text. Use `#17734A` (about 5.9:1) in the email and on the form button.
17. **UTM with anchors**: once `#pc-` anchors are used, the query must go *before* the `#`, or GA4 never sees it. The new `utm()` handles this.
18. **The `.txt` doesn't remind the owner** to check the footer, send a test, or paste the preview text. The new `.txt` starts with that checklist.
19. **Signup box copy in the plan** (§4.1): "Unsubscribe in one click" depends on Kit's unsubscribe page behaviour, which wasn't verified. Say "Unsubscribe any time from the link in every email." It also promises the fake-deal checklist, which doesn't exist yet (`/p/fake-deal-checklist.html`): use the no-checklist variant until it is published.
20. **Kit HTML forms don't sync**: after any change in Kit (form ID, redirect), re-copy the action URL. Note this next to `FOLLOW["kit"]` (§5.5).

---

## 3. Improved digest template (structure)

Subject: `Buy or wait: <product> is now a <buy|wait|fair price>[ + N recalls]` (60 characters or less, cut on a word, no caps-lock, no urgency words).
Preview text (Kit field): `<first store price>; our good price is <line>. Inside: <N> more price lines, <N> new recalls, <N> new guides.` (140 characters or less).

1. Masthead line: `Verdict Picks · Saturday Buy or Wait · <date>` (13 px grey).
2. **This week's one call** (about 45 words): the top verdict change from the git diff, with a bold verdict and its "(was …)". Then the first sentence of `why`, our good price, one dated non-Amazon store fact, and two links: "Why, and which model to get" (guide) · "Its price line" (`#pc-key`).
3. **Other price lines that moved** (up to 4): other verdict changes, then "good" line changes ("our line moved to under $15 (was under $25)"), each with one store fact and a "Guide" link. "N more on Price Check" if there are more.
4. **New on Price Check** (one line): the count of new entries and the guides they came from.
5. **New recalls in things we cover** (up to 4): product · recalled date · hazard from the CPSC title · CPSC notice link. Then the standing line, "Check the model number on the label, not the brand on the box: search Recall Check." With no recalls: "None this week in our categories."
6. **New guides this week** (up to 4 titles).
7. **Grandma June this week** (the Toon episode nearest Saturday).
8. **Reader question** (when `daily/reader-questions.md` has one).
9. **Reply prompt:** "About to buy something? Hit reply and tell us what and why…"
10. Footer line (no Amazon name). The **Kit template** adds the postal address and the unsubscribe link, never the repo.

A week with no changes builds a 105-word email (subject "Buy or wait: this week's price lines"). That is the plan's own fallback ("cut it to the one call + recalls").

Sample output for 2026-12-05 from the new builder (plain-text part, abridged):

```
Subject: Buy or wait: Fanttik X8 Apex is now a buy + 4 recalls
Preview text: $69.99 at fanttik.com; our good price is under $75. Inside: 27 more price lines, 4 new recalls, 3 new guides.

This week's one call
Fanttik X8 Apex: BUY NOW (was fair price). Fanttik's own store is $20 below its Oct 26 price on Dec 5, 2026, and its holiday sale is reported to run through Dec 6 (TechWalls). Our good price: under $75; seen: $69.99 at fanttik.com (checked Dec 5).
Why, and which model to get · Its price line

Other price lines that moved
AstroAI L7 cordless inflator: WAIT (was fair price). Good price under $30. Seen: $41.99 at Target. Guide
Apple AirTag 2 (4-pack): FAIR PRICE (was buy now). Good price under $85. Seen: List $99 at Apple. Guide
Hopkins SubZero 26 in snow brush and scraper: FAIR PRICE, our line moved to under $15 (was under $25). Seen: $24.94 at Walmart. Guide
New on Price Check: 24 models with our buy-or-wait lines (from Apple AirTag 2 Review, Best Smart Glasses of 2026, Humidifier Distilled Water Cost and more). See them all

New recalls in things we cover
HOMEAL Adult Portable Bed Rails (recalled Nov 25, 2026): Risk of serious injury or death from entrapment and asphyxiation. CPSC notice
… (Easymake bed rails, Justforjoyful magnets, Sonew hair dryers)
Check the model number on the label, not the brand on the box: search Recall Check.

New guides this week  (3 titles)   ·   Grandma June this week  (ep 8)   ·   reply prompt   ·   footer
```

Known limit: building a past Saturday diffs that week's baseline against **today's** file, so backfills over-count. Live Saturday builds are exact.

---

## 4. Builder changes: replacement `scripts/build_digest.py`

Most lines change, so here is the whole file. It was tested against the repo data for 2026-11-21, 11-28, 12-05 and 12-12: no Amazon string, subjects 36–58 characters, preview 48–117 characters, 105–397 words, and every guide link resolves.

```python
#!/usr/bin/env python3
"""Saturday "Buy or Wait" email (research/readership-growth-2026-12.md, 4.3), built on Saturday as the last step of the
weekly refresh (so that morning's Price Check and Recall Check changes are in it) for the owner to paste into Kit and
schedule for Saturday 9:00 a.m. New York.

  python3 scripts/build_digest.py [YYYY-MM-DD] [--out=DIR]   # the Saturday it goes out (default: the coming Saturday)
Writes daily/digest/<date>.html (email body) and daily/digest/<date>.txt (subject, preview text, checklist, plain text).

What "moved" means: an entry in brand/price-check.json whose verdict or "good" line differs from the file as it stood at
the end of the previous Saturday (git), or an entry added since. Verdict changes come first; the biggest one is the
week's one call, written from that entry's own fields (never the free-text changelog). New recalls are the CPSC links on
brand/pages/recall-check.html that were not on the page a week ago. Guides: daily/queue.json, published in the window.
Toon: shorts/youtube-ids.json. Reader question: daily/reader-questions.md ("## Question" then the answer).

Rules: no Amazon URL, no Amazon name, image, logo or price anywhere (Associates Trademark Guidelines item 3(iv): no Amazon
Marks "in offline material or email"); the guides carry the links and the disclosure. Every link gets UTM tags. The
footer (postal address, unsubscribe) comes from the Kit email template: never put the owner's address in this repo.
"""
import datetime, html, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import site_index

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOG = "https://acts39.blogspot.com"
LAB = {"buy": "BUY NOW", "ok": "FAIR PRICE", "wait": "WAIT"}
RANK = {"buy": 0, "wait": 1, "ok": 2}           # a new "buy" is the most useful call, then a new "wait"
INK, GREEN, GREY = "#1B2A41", "#17734A", "#555"  # #17734A on white is 5.9:1 (the site green #1E8E5A is 4.2:1)
AMAZON_DEVICES = r"\b(echo|kindle|fire tv|alexa|ring|blink|eero|prime)\b"


def utm(u, issue):
    base, _, frag = u.partition("#")                # the query goes before the #anchor, or GA4 never sees it
    return base + ("&" if "?" in base else "?") + f"utm_source=kit&utm_medium=email&utm_campaign=bow-{issue}" + (f"#{frag}" if frag else "")


def git_json(path, before):
    """The file as it stood at the end of `before` (a date), or None when git or the history is missing."""
    try:
        rev = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%H", f"--before={before}T23:59", "--", path],
                             capture_output=True, text=True, check=True).stdout.strip()
        return subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:{path}"], capture_output=True, text=True, check=True).stdout if rev else None
    except (OSError, subprocess.CalledProcessError):
        return None


def first_sentence(s, n=160):
    s = re.split(r"(?<=[.!?])\s+(?=[A-Z$])", s.strip())[0]
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def trim(s, n):
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"


def store_fact(street):
    """The first store price of the entry's 'street' line, e.g. '$69.99 at fanttik.com'."""
    return re.split(r";|\s\(", street)[0].strip()


def plain(s):
    return re.sub(r"\bAmazon\s+", "", s)          # "Amazon Echo Dot Max" -> "Echo Dot Max"


def price_moves(items, old_raw):
    old = {i["key"]: i for i in json.loads(old_raw)["items"]} if old_raw else None
    moves = []
    for i in items:
        p = (old or {}).get(i["key"])
        if old is None:                            # no history: fall back to entries checked this week, buys first
            moves.append((2, i, None)); continue
        if p is None:
            moves.append((3, i, None))
        elif p.get("verdict") != i.get("verdict"):
            moves.append((0, i, p.get("verdict")))
        elif p.get("good") != i.get("good"):          # a new "great" line alone is not news
            moves.append((1, i, p.get("good")))
    return sorted(moves, key=lambda m: (m[0], RANK.get(m[1].get("verdict"), 3), m[1].get("checked", "")[::-1]))


def short_name(n):
    """CPSC titles ("Yucenan Recalls Sonew Hair Dryers Due to Risk of ...") down to the product ("Sonew Hair Dryers")."""
    m = re.search(r"\bRecalls\s+(.+?)(?:\s+Due to\b|;|$)", n)
    return trim(m.group(1) if m else n, 60)


def new_recalls(page, old_page):
    cards = re.findall(r'<b class="n">(.*?)</b><p class="h">(.*?)</p>.*?<p class="m">Recalled ([A-Z][a-z]{2} \d{1,2}, \d{4}).*?'
                       r'<a class="go" href="([^"]+)"', page, re.S)
    seen = set(re.findall(r'<a class="go" href="([^"]+)"', old_page or ""))
    def hazard(h, u):                                # the CPSC title in the URL says it best: "...-Due-to-Risk-of-Burns"
        m = re.search(r"Due-to-(.+?)(?:-Violate|-Sold|$)", u, re.I)
        return m.group(1).replace("-", " ").lower().capitalize() if m else trim(h, 70)
    return [(short_name(html.unescape(n)), hazard(html.unescape(h), u), d, u) for n, h, d, u in cards if old_page is not None and u not in seen]


def main(day, out):
    today = datetime.date.today()
    sat = datetime.date.fromisoformat(day) if day else today + datetime.timedelta((5 - today.weekday()) % 7)
    since = sat - datetime.timedelta(days=7)        # the previous issue's Saturday: the file as it stood that evening is the baseline
    issue = sat.isoformat()
    pc = json.loads((ROOT / "brand" / "price-check.json").read_text(encoding="utf-8"))
    q = json.loads((ROOT / "daily" / "queue.json").read_text(encoding="utf-8"))["queue"]
    ids = json.loads((ROOT / "shorts" / "youtube-ids.json").read_text(encoding="utf-8"))
    posts = site_index.publisher_posts()
    old_raw = git_json("brand/price-check.json", since.isoformat())
    items = pc["items"] if old_raw else [i for i in pc["items"] if i.get("checked") and datetime.date.fromisoformat(i["checked"]) > since]
    allm = price_moves(items, old_raw)
    moves = [m for m in allm if m[0] < 3]                      # verdict and line changes
    added = [m[1] for m in allm if m[0] == 3]                  # entries new on Price Check this week
    rc_page = (ROOT / "brand" / "pages" / "recall-check.html").read_text(encoding="utf-8")
    recalls = new_recalls(rc_page, git_json("brand/pages/recall-check.html", since.isoformat()))
    guides = [e for e in q if e.get("status") == "published" and e.get("url") and e.get("date")
              and since < datetime.date.fromisoformat(e["date"]) <= sat]
    toon = [(k, v) for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict) and v.get("id") and v.get("publish_at")
            and since < datetime.date.fromisoformat(v["publish_at"][:10]) <= sat + datetime.timedelta(days=6)]
    toon.sort(key=lambda kv: abs((datetime.date.fromisoformat(kv[1]["publish_at"][:10]) - sat).days))

    def guide(i):
        return (posts.get(i.get("guide"), {}).get("url") or next((e["url"] for e in q if e.get("key") == i.get("guide") and e.get("url")), None))

    def pc_anchor(i):
        return f'{BLOG}/p/price-check.html#pc-{i["key"]}'

    def a(u, t, bold=True):
        w = "font-weight:700;" if bold else ""
        return f'<a href="{html.escape(utm(u, issue))}" style="color:{GREEN};{w}">{html.escape(t)}</a>'

    h2 = lambda t: f'<h2 style="font-size:19px;color:{INK};margin:24px 0 6px;">{html.escape(t)}</h2>'
    p = lambda s, extra="": f'<p style="margin:0 0 12px;{extra}">{s}</p>'

    top = moves[0][1] if moves else None
    was = moves[0][2] if moves and moves[0][0] == 0 else None
    n_rc = len(recalls)
    # Subject: the one call + the recall count, at most 60 characters, cut on a word.
    if top:
        verb = ({"buy": "is now a buy", "ok": "is now a fair price", "wait": "is now a wait"} if was else
                {"buy": "is a buy", "ok": "is a fair price", "wait": "is a wait"})[top["verdict"]]
        name, room = re.sub(r"\s*\(.*?\)", "", plain(top["name"])).split(), 60 - len("Buy or wait:  ") - len(verb)
        while len(name) > 2 and len(" ".join(name)) > room:
            name.pop()                                 # "Rubbermaid Brilliance Leak-Proof Containers" -> "Rubbermaid Brilliance"
        subject = f"Buy or wait: {' '.join(name)} {verb}"
    else:
        subject = "Buy or wait: this week's price lines"
    if n_rc and len(subject) + len(f" + {n_rc} recalls") <= 60:
        subject += f" + {n_rc} recall{'s' if n_rc > 1 else ''}"
    subject = trim(subject, 60)
    # Preview text: what the subject does not say (the reason), then what else is inside. Kit allows 150; ~100 shows.
    rest = [f"{len(moves) - 1 + len(added)} more price lines" if len(moves) + len(added) > 1 else "", f"{n_rc} new recalls" if n_rc else "",
            f"{len(guides)} new guides" if guides else ""]
    lead = (f"{store_fact(top['street'])}; our good price is {top['good']}." if top and "$" in store_fact(top["street"])
            else f"Our good price: {top['good']}." if top else "This week's price lines, recalls and new guides.")
    pre = plain(lead) + (" Inside: " + ", ".join(x for x in rest if x) + "." if any(rest) else "")
    pre = pre if len(pre) <= 140 else plain(lead)

    parts = [p(f'Verdict Picks · Saturday Buy or Wait · {sat:%B %-d, %Y}', f"font-size:13px;color:{GREY};")]
    if top:
        g = guide(top) or pc_anchor(top)
        change = f" (was {LAB[was].lower()})" if moves[0][0] == 0 else ""
        parts += [h2("This week's one call"),
                  p(f'<strong>{html.escape(plain(top["name"]))}: {LAB[top["verdict"]]}{change}.</strong> '
                    f'{html.escape(plain(first_sentence(top["why"], 240)))} Our good price: {html.escape(top["good"])}; '
                    f'seen: {html.escape(store_fact(top["street"]))} (checked {datetime.date.fromisoformat(top["checked"]):%b %-d}).'),
                  p(f'{a(g, "Why, and which model to get")} · {a(pc_anchor(top), "Its price line", bold=False)}')]
    if len(moves) > 1:
        parts.append(h2("Other price lines that moved"))
        parts.append(f'<ul style="margin:0 0 12px;padding-left:20px;">')
        for _, i, w in moves[1:5]:
            tag = (f"{LAB[i['verdict']]} (was {LAB[w].lower()})" if _ == 0 else
                   f"{LAB[i['verdict']]}, our line moved to {html.escape(i['good'])} (was {html.escape(w)})" if _ == 1 and w else LAB[i["verdict"]])
            parts.append(f'<li style="margin-bottom:6px;"><strong>{html.escape(plain(i["name"]))}</strong>: {tag}. '
                         f'{"" if _ == 1 else "Good price " + html.escape(i["good"]) + ". "}{"Seen: " + html.escape(store_fact(i["street"])) + ". " if "$" in store_fact(i["street"]) else ""}'
                         f'{a(guide(i) or pc_anchor(i), "Guide", bold=False)}</li>')
        if len(moves) > 5:
            parts.append(f'<li>{len(moves) - 5} more on {a(BLOG + "/p/price-check.html", "Price Check", bold=False)}</li>')
        parts.append("</ul>")
    if added:
        gs = sorted({posts.get(i.get("guide"), {}).get("title", "").split(":")[0] for i in added} - {""})
        parts.append(p(f'New on Price Check: {len(added)} models with our buy-or-wait lines'
                       + (f' (from {html.escape(", ".join(gs[:3]))}{" and more" if len(gs) > 3 else ""})' if gs else "") + '. '
                       + a(BLOG + "/p/price-check.html", "See them all", bold=False)))
    parts.append(h2("New recalls in things we cover" if recalls else "Recalls"))
    if recalls:
        parts.append('<ul style="margin:0 0 12px;padding-left:20px;">')
        parts += [f'<li style="margin-bottom:6px;"><strong>{html.escape(n)}</strong> (recalled {d}): {html.escape(trim(h, 80))}. '
                  f'<a href="{html.escape(u)}" style="color:{GREEN};">CPSC notice</a></li>' for n, h, d, u in recalls[:4]]
        parts.append("</ul>")
    parts.append(p(f'{"None this week in our categories. " if not recalls else ""}Check the model number on the label, not the brand on the box: '
                   f'{a(BLOG + "/p/recall-check.html", "search Recall Check")}.'))
    if guides:
        parts.append(h2("New guides this week"))
        parts.append('<ul style="margin:0 0 12px;padding-left:20px;">')
        parts += [f'<li style="margin-bottom:6px;">{a(e["url"], plain(e["title"]))}</li>' for e in guides[:4]]
        parts.append("</ul>")
    if toon:
        k, v = toon[0]
        parts += [h2("Grandma June this week"),
                  p(f'Verdict Picks Toon, episode {k[2:]}: {html.escape(v.get("title", "").rstrip(".?!"))}. {a("https://youtube.com/shorts/" + v["id"], "Watch (1 min)")}')]
    rq = ROOT / "daily" / "reader-questions.md"
    if rq.exists():
        m = re.search(r"^## (.+?)\n\n(.+?)(?:\n## |\Z)", rq.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            parts += [h2("Reader question"), p(f"<strong>{html.escape(m.group(1))}</strong>"), p(html.escape(m.group(2).strip()))]
    parts += [p("<strong>About to buy something?</strong> Hit reply and tell us what and why. We answer one question each Saturday "
                "(first name only, with your permission)."),
              f'<hr style="border:0;border-top:1px solid #ddd;margin:20px 0 12px;">',
              p("You get this because you signed up at acts39.blogspot.com. This email has no affiliate links. Our guides do, "
                "and each guide says so where the links are.", f"font-size:12px;color:{GREY};")]
    body = "\n".join(parts)

    if re.search(r"amazon\.|amzn\.|\bamazon\b", body, re.I):
        sys.exit("digest names or links Amazon: remove it (Trademark Guidelines 3(iv))")
    warn = sorted(set(m.lower() for m in re.findall(AMAZON_DEVICES, re.sub(r"<[^>]+>", " ", body), re.I)))
    text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(p|li|h2)>|<hr[^>]*>", "\n", body)))
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    words = len(text.split())
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{sat}.html").write_text(body + "\n", encoding="utf-8")
    check = ["Kit: new broadcast, paste the HTML in the HTML block, subject and preview text from above.",
             "Kit preview: the footer shows the postal address and the Unsubscribe link (template {{ address }} and {{ unsubscribe_url }}).",
             "Send a test to yourself; click every link once.", "Schedule Saturday 9:00 a.m. America/New_York."]
    if warn:
        check.insert(0, f"Amazon device names in the body ({', '.join(warn)}): keep only if needed to name the model.")
    if words > 400:
        check.insert(0, f"{words} words: over the 400-word target; cut the list, not the one call.")
    (out / f"{sat}.txt").write_text(f"Subject: {subject}\nPreview text: {pre}\n\nBefore you schedule:\n" + "".join(f"- {c}\n" for c in check)
                                    + f"\n---\n\n{text}\n", encoding="utf-8")
    print(f"{out / f'{sat}.html'}  subject: {subject!r} ({len(subject)} ch)  preview: {len(pre)} ch  {words} words  "
          f"({len(moves)} moved, {n_rc} recalls, {len(guides)} guides, {len(toon)} Toon){'  history: none, fell back to checked dates' if not old_raw else ''}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--out")]
    out = next((pathlib.Path(a.split("=", 1)[1]) for a in sys.argv[1:] if a.startswith("--out=")), ROOT / "daily" / "digest")
    main(args[0] if args else None, out)
```

Notes:
* It needs `git` and history in the checkout (sessions have both). Without them it falls back to "checked this week, buys first", and the print line says so.
* `--out=DIR` writes elsewhere (for tests). The default is still `daily/digest/`.
* Still out of scope, as in the plan: the `--kit-draft` API call. Keep the paste flow until the owner confirms the API works on Free.

Regenerate the sample after replacing the file: `python3 scripts/build_digest.py 2026-12-05`. That overwrites the stale `daily/digest/2026-12-05.*`.

---

## 5. Signup copy and markup, ready for the Kit form

Colours follow the site (`#1B2A41` ink, green darkened to `#17734A` for AA contrast). `font-size:16px` on the input stops iOS zoom. Replace `KIT_ACTION` with the exact `action` URL from Kit's **HTML** embed (form "Saturday list — site"). The email field name in Kit's HTML embed is `email_address`; confirm it in the pasted code. Two placeholders, two variants: **A** while `/p/fake-deal-checklist.html` doesn't exist, **B** after it does.

### 5.1 Slim box after the verdict box (top of posts)

```html
<div class="vp-signup-slim" style="border:1px solid #cfd8dc;border-radius:10px;padding:10px 12px;margin:0 0 20px;background:#fff;">
<p style="margin:0 0 6px;font-size:15px;color:#1B2A41;"><strong>Not buying today?</strong> Get the Saturday Buy-or-Wait list: the price lines that moved and new recalls, one email a week.</p>
<form action="KIT_ACTION" method="post" target="_blank" style="display:flex;flex-wrap:wrap;gap:8px;margin:0;">
<label for="vp-email-top" style="position:absolute;left:-9999px;">Email address</label>
<input id="vp-email-top" type="email" name="email_address" required placeholder="you@example.com" autocomplete="email" style="flex:1 1 200px;min-width:0;font-size:16px;padding:9px 11px;border:2px solid #1B2A41;border-radius:8px;">
<button type="submit" style="font-weight:700;font-size:15px;padding:9px 14px;border:0;border-radius:8px;background:#17734A;color:#fff;cursor:pointer;">Get Saturday's list</button>
</form>
<p style="margin:6px 0 0;font-size:12.5px;color:#666;">Free. No affiliate links in the email. Unsubscribe any time.</p>
</div>
```

### 5.2 Full box at the end of every post (replaces the header of `follow_block()` when the form exists)

```html
<div class="vp-follow" id="follow" style="border:2px solid #1B2A41;border-radius:16px;padding:18px 20px;background:#F7F5F0;margin:1.6em 0;">
<div style="font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#17734A;">The Saturday Buy-or-Wait list</div>
<h3 style="margin:.3em 0 .4em;color:#1B2A41;font-size:1.3em;">Know when to buy, and when to wait</h3>
<p style="margin:0 0 .8em;font-size:16px;color:#333;">One short email every Saturday morning: the Price Check calls that changed this week, new recalls in the things we cover, and the week's new guides. Free. No affiliate links in the email, and brands can't buy a mention.</p>
<form action="KIT_ACTION" method="post" target="_blank" style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 .6em;">
<label for="vp-email" style="position:absolute;left:-9999px;">Email address</label>
<input id="vp-email" type="email" name="email_address" required placeholder="you@example.com" autocomplete="email" style="flex:1 1 220px;min-width:0;font-size:16px;padding:11px 12px;border:2px solid #1B2A41;border-radius:9px;">
<button type="submit" style="font-weight:700;font-size:15px;padding:11px 16px;border:0;border-radius:9px;background:#17734A;color:#fff;cursor:pointer;">Send me Saturday's list</button>
</form>
<!-- A (now): -->
<p style="margin:0 0 .9em;font-size:13px;color:#666;">We'll email you a link to confirm. We use Kit to send the list; we never sell or share your address. Unsubscribe any time. <a href="/p/privacy-cookie-policy.html" style="color:#1B2A41;">Privacy policy</a></p>
<!-- B (once the checklist page is live), replace the line above with:
<p style="margin:0 0 .9em;font-size:13px;color:#666;">Confirm your address and we'll send the printable 10-minute fake-deal checklist right away. We use Kit to send the list; we never sell or share your address. Unsubscribe any time. <a href="/p/privacy-cookie-policy.html" style="color:#1B2A41;">Privacy policy</a></p> -->
<p style="margin:0;font-size:14px;color:#333;">Or follow without email: [Follow on Blogger] [RSS feed] [YouTube] buttons as now · <a href="/p/follow-verdict-picks.html" style="color:#1B2A41;font-weight:700;">every option</a></p>
</div>
```

### 5.3 Follow page (`brand/pages/follow.html`): new opening, thanks block and fixed promises

Replace lines 3–16 (intro, "The short version", "Email digest") with:

```html
<style>#thanks{display:none}#thanks:target{display:block}</style>
<div id="thanks" style="border:2px solid #17734A;border-radius:14px;padding:14px 18px;background:#F1F8F4;margin:0 0 1.2em;">
<p style="margin:0;font-size:17px;color:#1B2A41;"><strong>You're on the list. Thank you.</strong> Your first Saturday Buy-or-Wait arrives this Saturday morning (US Eastern). If it isn't in your inbox, check Promotions or Spam and move it to your inbox once, so the next one lands there. While you wait: <a href="/p/price-check.html">Price Check</a> · <a href="/p/recall-check.html">Recall Check</a>.</p>
</div>
<p style="font-size:1.15em;color:#1B2A41;font-weight:600;">Know when to buy, and when to wait: get the Saturday Buy-or-Wait list. Or follow the new guides on Blogger, YouTube or your feed reader.</p>

<!-- the full box from 5.2 goes here, without its "Or follow without email" line -->

<h3 style="color:#1B2A41;">What the Saturday email is</h3>
<p>One email every Saturday morning, US Eastern time, and nothing in between except an urgent recall alert for a product we recommend (never more than two emails in a week). Each issue has:</p>
<ul>
<li><strong>This week's one call:</strong> the product whose verdict changed most usefully on <a href="/p/price-check.html">Price Check</a>, with our "good price" line and a dated price from a store.</li>
<li><strong>Other price lines that moved</strong>, and new entries.</li>
<li><strong>New recalls</strong> in the kinds of things we cover, from <a href="/p/recall-check.html">Recall Check</a>, with the CPSC notice.</li>
<li><strong>The week's new guides</strong>, the Verdict Picks Toon episode and one reader question answered.</li>
</ul>
<p>No affiliate links in the email (they live on the guides, marked), no sale countdowns, no "sponsored" slots. Hit reply to any issue with a question about something you're about to buy.</p>
```

Then, in order: Google favorites (keep lines 21–23), Follow on Blogger (keep 18–19), YouTube and Pinterest (fix 28–29, below), Feed readers (keep 25–26), "What we will never do".

Line 29, YouTube:

```html
<p>The Verdict Picks Toon (one-minute comic stories about the products in our guides) and the season videos are on <a href="https://www.youtube.com/@profhlab" rel="noopener" target="_blank">Prof H Lab on YouTube</a>. Every guide also ends with a "Save to Pinterest" button; saving a guide to a board is the simplest way to find it again when a sale hits.</p>
```

Lines 32–36, "What we will never do":

```html
<ul>
<li>Sell or share your email address.</li>
<li>Send more than two emails in a week, or any email without an unsubscribe link.</li>
<li>Put affiliate links in the email, or hide that a link on a guide is a paid link.</li>
<li>Let a brand pay for a verdict, a mention or a place in the email.</li>
</ul>
```

Kit setting: after confirmation, redirect to `https://acts39.blogspot.com/p/follow-verdict-picks.html#thanks`. The `:target` rule shows the block with no JavaScript.

### 5.4 Sidebar gadget (`brand/gadgets/follow-sidebar.html`)

Line 4 becomes:

```html
<p style="margin:.3em 0 .6em;font-size:15px;line-height:1.45;color:#333;">The Saturday Buy-or-Wait list: price lines that moved and new recalls, one email a week.</p>
```

After it, add a compact form: the 5.1 form with `id="vp-email-side"`, the input on its own line (`flex:1 1 100%`) and the button full width. Line 7's YouTube link changes to `@profhlab`.

### 5.5 Code: `scripts/assemble_post.py` (form in `follow_block()`) and `scripts/publish_blogger.py` (slim box at publish)

`assemble_post.py:366-368`:

```python
# Ways to follow the blog. "kit" = the action URL from Kit's HTML embed of the form "Saturday list — site" (public, not a
# secret). Kit's HTML embed does not sync: re-copy it here after changing the form in Kit. Empty = no form anywhere.
FOLLOW = {"kit": "", "blogger": "https://www.blogger.com/follow.g?blogID=9072207571822466986",
          "rss": "https://acts39.blogspot.com/feeds/posts/default", "youtube": "https://www.youtube.com/@profhlab", "page": "/p/follow-verdict-picks.html"}

def signup_form(fid, label="Send me Saturday's list", pad="11px 12px"):
    """Kit raw HTML form (no script): posts to Kit in a new tab, Kit sends the confirmation (double opt-in)."""
    return (f'<form action="{html.escape(FOLLOW["kit"])}" method="post" target="_blank" style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 .6em;">'
            f'<label for="{fid}" style="position:absolute;left:-9999px;">Email address</label>'
            f'<input id="{fid}" type="email" name="email_address" required placeholder="you@example.com" autocomplete="email" '
            f'style="flex:1 1 220px;min-width:0;font-size:16px;padding:{pad};border:2px solid #1B2A41;border-radius:9px;">'
            f'<button type="submit" style="font-weight:700;font-size:15px;padding:{pad};border:0;border-radius:9px;background:#17734A;color:#fff;cursor:pointer;">{label}</button></form>')
```

(`html` is already imported in `assemble_post.py`; if it isn't, add it.) In `follow_block()`, delete the two `if FOLLOW["email"]` lines (374–375) and make the return start with the email part when the form exists:

```python
    if FOLLOW["kit"]:
        head = ('<div style="font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#17734A;">The Saturday Buy-or-Wait list</div>'
                '<h3 style="margin:.3em 0 .4em;color:#1B2A41;font-size:1.3em;">Know when to buy, and when to wait</h3>'
                '<p style="margin:0 0 .8em;font-size:16px;color:#333;">One short email every Saturday morning: the Price Check calls that changed this week, '
                'new recalls in the things we cover, and the week\'s new guides. Free. No affiliate links in the email, and brands can\'t buy a mention.</p>'
                + signup_form("vp-email") +
                '<p style="margin:0 0 .9em;font-size:13px;color:#666;">We\'ll email you a link to confirm. We use Kit to send the list; we never sell or share '
                'your address. Unsubscribe any time. <a href="/p/privacy-cookie-policy.html" style="color:#1B2A41;">Privacy policy</a></p>'
                '<p style="margin:0 0 .5em;font-size:14px;color:#333;">Or follow without email:</p>')
    else:
        head = ('<div style="font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#1E8E5A;">Follow Verdict Picks</div>'
                '<h3 style="margin:.3em 0 .4em;color:#1B2A41;font-size:1.3em;">Get the next guide when it lands</h3>'
                '<p style="margin:0 0 .9em;font-size:16px;color:#333;">A new guide most days: researched picks only, no sale pitches. Pick the way you like to follow:</p>')
    return ('<div class="vp-follow" id="follow" style="border:2px solid #1B2A41;border-radius:16px;padding:18px 20px;background:#F7F5F0;margin:1.6em 0;">'
            + head + '<div style="display:flex;flex-wrap:wrap;gap:10px;">' + "".join(buttons) + '</div>'
            f'<p style="margin:.8em 0 0;font-size:13px;color:#666;">Every option explained, and what we will never send: <a href="{FOLLOW["page"]}" style="color:#1B2A41;font-weight:700;">the follow page</a>.</p></div>\n')
```

`publish_blogger.py`: add the slim box at publish time, like `favorites_line`, so no post needs a rebuild. Insert it before `strip_comments` runs, because it anchors on the `<!--/VERDICT-BOX-->` marker:

```python
def signup_slim(html):
    """Slim Saturday-list signup right under the 3-second verdict box (research/expert-review-2026-12/08, 5.1).
    Only on posts that have the box; only when assemble_post.FOLLOW["kit"] is set."""
    import assemble_post as AP
    if not AP.FOLLOW["kit"] or "vp-signup-slim" in html or "<!--/VERDICT-BOX-->" not in html:
        return html
    box = ('<div class="vp-signup-slim" style="border:1px solid #cfd8dc;border-radius:10px;padding:10px 12px;margin:0 0 20px;background:#fff;">'
           '<p style="margin:0 0 6px;font-size:15px;color:#1B2A41;"><strong>Not buying today?</strong> Get the Saturday Buy-or-Wait list: '
           'the price lines that moved and new recalls, one email a week.</p>'
           + AP.signup_form("vp-email-top", "Get Saturday's list", "9px 11px") +
           '<p style="margin:0;font-size:12.5px;color:#666;">Free. No affiliate links in the email. Unsubscribe any time.</p></div>')
    return html.replace("<!--/VERDICT-BOX-->", "<!--/VERDICT-BOX-->" + box, 1)
```

and at line 582: `content = favorites_line(top_short(key, inline_images(strip_comments(signup_slim((pathlib.Path(P["dir"]) / "post.html").read_text(encoding="utf-8"))))))`.

Test once in Blogger's HTML view that `<form>` survives in a post, as the plan says, and submit one real address to see Kit's confirmation and the `#thanks` redirect.

### 5.6 Kit confirmation ("incentive") email: two small edits to plan §4.2

* Add after the button: "Not seeing our emails later? Check Promotions or Spam and move one to your inbox."
* Until the checklist exists, replace the checklist line with: "After you confirm, your first Saturday list arrives this Saturday morning (US Eastern)."

---

## 6. What is good and should stay

* **Kit Free is the right choice.** Every load-bearing claim checks out on Kit's own pages (10,000 subscribers, unlimited forms and broadcasts, API, no RSS or sequences, $33/$390 Creator). Keeping the email free of links and Amazon content also fits Kit's AUP comfortably.
* **No affiliate links, no Amazon prices and no Amazon images in email.** This rule matches Trademark Guidelines 3(iv) verbatim. Every price in the digest is a dated non-Amazon store price.
* **A person approves every send**; sessions never send. Double opt-in is on. No popups for 90 days. The digest is a utility (buy or wait), not a newsletter about the site.
* **UTM tags on every link**, a fixed day and name, a reply prompt for reader questions, and success metrics built on clicks and returning users rather than opens. The plan correctly discounts Apple MPP opens.
* The **builder's fail-closed guard** on Amazon URLs. Keep it, and extend it as shown.
* The follow page's **"What we will never do"** section and its honest list of ways to follow, including the removal of the retired Chrome Follow line.
* Price Check's **`#pc-<key>` anchors**: they make a precise email link possible. Use them.
