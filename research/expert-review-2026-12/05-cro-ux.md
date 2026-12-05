# 05 · CRO and mobile UX review: the 3-second verdict box, Key takeaways, jump link, favorites link, "Verify Before You Buy" footer

Reviewer: conversion-rate and mobile-UX pass. Measured December 5, 2026, on the live posts. No repo file was edited except this report and the screenshots in `research/expert-review-2026-12/shots/`.

Posts (URLs from `daily/queue.json` entries 35, 26, 36):
- CREAMi: https://acts39.blogspot.com/2026/11/ninja-creami-vs-deluxe-vs-swirl-2026.html
- Doorbell: https://acts39.blogspot.com/2026/11/video-doorbells-without-subscription.html
- Humidifier: https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html

## Top findings

| # | Severity | Finding |
|---|---|---|
| 1 | MAJOR | The "3-second verdict" is never on the first screen. On a phone the box starts **2.1 to 2.9 screens** down and its Amazon button **2.7 to 3.4 screens** down. On desktop the box starts 1.5 to 2.2 screens down. The 950-px bold lede, the nav and byline, and on the doorbell post the Short push it there. |
| 2 | MAJOR | The same pick and price appear 3 to 4 times in the first 4 phone screens (title, lede, box, Key takeaways). Box plus takeaways take **1.6 to 1.9 phone screens**. |
| 3 | MAJOR | "Jump to the comparison ↓" says one thing and goes somewhere else on 2 of 3 posts. On the doorbell post (phone) it lands on a table row that has lost its header. Every target is 12,000 to 15,000 px away. |
| 4 | MAJOR | The owner's "Before clicking Buy, run the model number through our 5-Minute Deal & Price Check Tool" line and the footer box "Verify Before You Buy (Verdict Picks Tools)" should not be applied as written. The line takes readers away from the only paid button, the footer box sits at about 97% of page depth, and the Toon page is not a verification tool. |
| 5 | MAJOR | We cannot measure any of this. Every one of the 802 Amazon links uses one tracking ID (`tag=verdictpicks-20`), so a click in the box cannot be told apart from a click in the buy box. Without that, no A/B test is possible. |
| 6 | MAJOR | The doorbell page weighs **4.47 MB in 81 requests** on a phone. 1.05 MB of that comes from www.youtube.com, because the Short's iframe sits in the first screen, where `loading="lazy"` does nothing. |
| 7 | MINOR | Several tap targets are too small: "Skip to the buy box ↓" is 158×20 px, the "Guides:" strip and the Short's links are 18 px high. The pick name is green with no link, the same colour the stylesheet gives Amazon text links, so readers will tap it. That green on the box background measures 3.9:1. |
| 8 | MINOR | The favorites button is fine as a tap target (321×48) but sits alone at 97.5% of page depth, after the Follow block. It belongs inside that block. |
| 9 | MINOR | On desktop the Blogger theme's header photo is the LCP element (229 KB). LCP is 0.3 to 0.5 s on a fast line and 5 to 9 s on a slow-4G-class line. The phone header tagline runs to 5 lines and carries an unverified claim. |

There is no BLOCKER. The box shows no Amazon price, rating or review count. Its Amazon link has `rel="nofollow sponsored noopener"`, and so does every other Amazon link on the three pages (I checked all of them in the browser). The byline's paid-link disclosure sits above the box, about 180 px before the first Amazon button. One of the fixes below moves the byline under the box, and it only stays compliant if the disclosure line moves above the button inside the box, as written below.

---

## 1. Method

- Playwright Chromium, `require('playwright')`, run through the session proxy. Phone: iPhone 13 profile (mobile user agent, DPR 3, touch) at **390×844**. Blogger redirects that to the `?m=1` mobile template, which is what real phone readers get. Desktop: **1280×900**.
- Positions come from `getBoundingClientRect()` plus `scrollY` (document px from the top). "Screens" means document px ÷ viewport height (844 or 900).
- Weight is the sum of CDP `Network.loadingFinished.encodedDataLength`, measured from navigation to load + 4 s, with no scrolling. LCP and CLS come from a `PerformanceObserver` (`largest-contentful-paint`, `layout-shift`, buffered) injected before navigation.
- Each page was run twice: unthrottled (through a datacenter proxy, so faster than real users), and throttled the Lighthouse-mobile way: 150 ms RTT, 1.6 Mbps down, 4× CPU slowdown.
- Prototype: on the live DOM in the browser (nothing published), I applied the proposed order and styles from section 4 and measured again. The screenshots are `shots/proto-*`.
- Screenshots: `shots/<post>-<mobile|desktop>-screen1.png` and `-screen2.png` (the first two screens), `-verdict-box.png`, `-after-jump.png` (the result of tapping the jump button) and `-end-favorites.png`.

## 2. Measurements

### 2.1 Where things sit (document px; screens in brackets)

| Post · viewport | H1 | Toon Short | Verdict box (height) | First Amazon button | Key takeaways (height) | First Amazon link outside the box | Jump target | Favorites link | Page height |
|---|---|---|---|---|---|---|---|---|---|
| CREAMi · 390 | 22 | none | **1,771 (2.10)** · 693 | **2,262 (2.68)**, in the box | 2,485 (2.94) · 876 | 4,905 (5.8) | #compare 14,669 (17.4) | 53,666 (63.6) | 55,061 |
| CREAMi · 1280 | 36 | none | 1,337 (1.49) · 383 | 1,596 (1.77) | 1,742 · 414 | 3,194 | 15,262 | 38,043 | 39,286 |
| Doorbell · 390 | 22 | 323 to 1,006 | **2,426 (2.87)** · 641 | **2,865 (3.39)** | 3,089 · 713 | 11,665 | #vp-table 12,136 (14.4) | 54,710 | 56,146 |
| Doorbell · 1280 | 36 | 286 to 945 | 1,984 (2.20) · 356 | 2,216 (2.46) | 2,362 · 332 | 14,618 | 14,921 | 38,890 | 40,132 |
| Humidifier · 390 | 22 | none | **1,842 (2.18)** · 693 | **2,333 (2.76)** | 3,036 · 957 ("What we checked" box sits between them) | 5,462 | #math 13,613 (16.1) | 51,554 | 52,990 |
| Humidifier · 1280 | 36 | none | 1,337 (1.49) · 408 | 1,621 (1.80) | 2,028 · 495 | 3,487 | 14,904 | 36,864 | 38,106 |

What fills the space above the box on a phone, in order:
- Blogger header with a 5-line tagline: about 164 px.
- H1 and date.
- Cover image: about 186 px. It repeats the H1 as a graphic.
- **Lede**: 891 to 1,033 px. Its inline style is `font-size:1.25em;line-height:1.5;font-weight:600`, which the `?m=1` template renders at **23.75 px, weight 600**. It runs 129 to 151 words: `posts/2026-11-ninja-creami-vs-deluxe-vs-swirl/src/00-easy.html:7`, `posts/2026-11-video-doorbells-without-a-subscription/src/00-easy.html:4`, `posts/2026-12-humidifier-distilled-water-monthly-cost/src/00-easy.html:7`.
- "Guides:" strip.
- Byline with the disclosure, about 190 px.
- On the doorbell post, the Toon Short's 9:16 iframe comes first: 684 px (`scripts/publish_blogger.py:507-515` puts it at the very top of the post).

See `shots/creami-mobile-screen1.png` and `-screen2.png`: both phone screens are cover, lede and nav, and no verdict.

### 2.2 Weight, requests, LCP, CLS

| Post · viewport | Transferred | Requests | Scripts | Images | Largest hosts | LCP unthrottled | LCP throttled (slow 4G, 4× CPU) | CLS |
|---|---|---|---|---|---|---|---|---|
| CREAMi · 390 | 1.84 MB | 57 | 0.97 MB | 0.51 MB | gstatic 405 KB, actsb.github.io 397 KB, blogger.com 320 KB, AdSense 255 KB, fonts 176 KB | 1.84 s* | 1.88 s | 0.005 |
| CREAMi · 1280 | 2.14 MB | 55 | 1.01 MB | 0.84 MB | + theme header photo 229 KB | 0.38 s | 5.0 s | 0 |
| Doorbell · 390 | **4.47 MB** | **81** | 2.41 MB | 1.63 MB | actsb.github.io 1.42 MB, **youtube.com 1.05 MB**, gstatic 905 KB | 0.47 s | 1.58 s | 0 |
| Doorbell · 1280 | 4.02 MB | 77 | 2.03 MB | 1.60 MB | youtube.com 1.14 MB | 0.31 s | 8.9 s | 0 |
| Humidifier · 390 | 2.09 MB | 60 | 0.97 MB | 0.73 MB | actsb.github.io 615 KB | 0.50 s | 1.36 s | 0 |
| Humidifier · 1280 | 2.18 MB | 58 | 1.01 MB | 0.87 MB | theme photo 229 KB | 0.50 s | 5.2 s | 0 |

\* On the first (cold) CREAMi run, the proxy was slow on the first connection. TTFB was 709 ms there, against 110 to 280 ms on the other pages.

Notes:
- In every run the final LCP element is the Blogger theme's `DIV.bg-photo` (the header background photo), not post content. The lede paragraph is the text LCP candidate, at 0.3 to 0.9 s.
- On the phone template the photo is small (153,600 px²) and LCP is good (1.4 to 1.9 s throttled, under Google's 2.5 s "good" line).
- On desktop the photo is 614,400 px² and 229 KB from themes.googleusercontent.com. It is the reason throttled desktop LCP reaches 5 to 9 s. Real desktop users on broadband will be close to the unthrottled 0.3 to 0.5 s. This is a theme setting, not a post problem (finding 9).
- AdSense is on the site: `pagead2.googlesyndication.com` loads 255 to 289 KB on every page, and there is an `ins.adsbygoogle` with zero height. No ad rendered in any of my runs. This answers the question in OWNER-PROPOSALS item D, "is AdSense actually on the site?": the script is.
- 7 to 8 iframes per page: the Short, 2 or 3 lower YouTube embeds, the comment frame, reCAPTCHA and ad frames. The lower embeds do lazy-load. youtube.com is absent from the CREAMi and humidifier totals because those posts have no top Short.

### 2.3 Tap targets (CSS px, measured on the phone)

| Element | Size | Verdict |
|---|---|---|
| Box "See today's price on Amazon →" | 268×52 | OK (≥48). It does not span the full width: 268 of 326 px available. |
| Box "Jump to the comparison ↓" | 209×48 | OK |
| Key takeaways "Skip to the buy box ↓" | **158×20** | Too small for a navigation control (Apple 44 / Google 48). |
| "Guides:" strip links (Robot Vacuums … Follow) | 44 to 115 × **18** | Too small. Links are separated only by " · ". |
| Doorbell Short links (Watch on YouTube / Subscribe to Prof H Lab / All episodes) | 81 to 158 × **18** | Too small, and packed together. |
| "Add Verdict Picks to your Google favorites" | 321×48 | OK |

Contrast:
- Amazon button (#1B2A41 on #F59E0B): 6.7:1, OK.
- Box disclosure (#666 on #F7FAF8): 5.5:1, OK.
- **Pick name (#1E8E5A on #F7FAF8): 3.9:1.** At 18 px bold this is just under the 18.66 px "large text" threshold, so it fails AA's 4.5:1.

### 2.4 Prototype: the fixes in section 4 applied in the browser to the live pages

| | Phone: box top | Phone: Amazon button | Desktop: box top | Desktop: Amazon button |
|---|---|---|---|---|
| Today | 1,771 / 2,426 / 1,842 | 2,262 / 2,865 / 2,333 (2.7 to 3.4 screens) | 1,337 / 1,984 / 1,337 | 1,596 / 2,216 / 1,621 |
| A. Lede at 1.05em, weight 400; nav and byline under the box; disclosure above the button; Short under Key takeaways | 1,191 / 1,182 / 1,221 | 1,729 / 1,669 / 1,759 | 1,053 / 1,023 / 1,053 | 1,328 / 1,248 / 1,328 |
| A + B. Lede cut to its first 2 sentences (78 to 83 words) | 862 / 912 / 892 | **1,400 / 1,399 / 1,430 (1.66 to 1.69 screens)** | 903 | **1,128 to 1,178** |
| A + B + C. Cover image under the box | **652 / 702 / 682 (box on screen 1)** | **1,189 / 1,189 / 1,219 (1.41 to 1.44)** | 455 | **680 to 730 (on screen 1)** |

Order is CREAMi / doorbell / humidifier. Screenshots: `shots/proto-*-screen1.png`, `-screen2.png`.

A + B moves the Amazon button about 1,000 to 1,500 px up on phones (doorbell: 2,865 → 1,399). A + B + C puts the box's top on the first phone screen and the button on the first desktop screen.

---

## 3. Findings and fixes

### MAJOR 1: The "3-second verdict" sits 2 to 3 phone screens down

**Evidence:** section 2.1. The box is built to answer "which one?" fast, but a phone reader sees the header, the cover, and about 700 px of 23.75 px semibold lede first. On the doorbell post, a 684-px Short comes before all of that. Box readers who never scroll past the lede never see the button.

**Fix, in order of value:**

**(a) Lede style and length.** In `src/00-easy.html` of each guide, and in the README rule for new posts:

```html
<!-- before -->
<p style="font-size:1.25em;line-height:1.5;color:#1B2A41;font-weight:600;">…147 words…</p>
<!-- after: the answer in ≤2 sentences, ≤60 words; first sentence bold -->
<p style="font-size:1.08em;line-height:1.55;color:#1B2A41;"><strong>Ninja sells its CREAMi in three families whose pints do not fit each other, so pick the pint first.</strong> For one or two people the 7-in-1 (NC301) is the value pick: $199.99 at Target on November 30, 2026, with the cheapest extra pints ($19.99 for two at Target).</p>
```

Constraint: `teaser_first()` in `scripts/assemble_post.py:65-85` finds the lede with `<p style="font-size:1\.25em;`. Change that regex to match the new style, e.g. `r'<p style="font-size:1\.(?:25|08)em;[^"]*">.*?</p>\s*<!--more-->\s*'`. Otherwise the teaser reorder silently stops working.

The removed sentences ("This guide compares…", "We compared published tests…; we did not test the machines ourselves") go to the line right under the box. **Keep the "we did not test" sentence visible above the fold-line of the box**, because it is the honesty statement the brief requires.

**(b) Move the "Guides:" strip and the byline under the box,** and put the box's disclosure **above** its button. Without the second half of that, the first paid link would come before any disclosure (README line 170: "the disclosure sits above the only paid links").

**(c) The doorbell post's Short goes under Key takeaways, not first.** `top_short()` (`scripts/publish_blogger.py:488-516`) inserts it right after `<div class="vp-post">`. Insert it after the Key-takeaways `</div>` instead, or after `<!--/VERDICT-BOX-->` if a post has no Key takeaways. Below the first screen, `loading="lazy"` can actually defer the 1 MB (MAJOR 6).

**(d) Optional, and needs a check (see the A/B list):** put the decorative cover under the box on phones. The prototype shows this is what gets the box onto screen 1. Blogger uses the first image for the home-page thumbnail and `og:image`, so check the home page and the share preview after one test post before rolling it out.

### MAJOR 2: The box, the lede and Key takeaways say the same thing

Evidence:
- **CREAMi:** "7-in-1 (NC301) … $199.99 at Target" appears in the lede, in the box "Price line" and in takeaways bullet 1 (`src/00-easy.html:11`). "Pints do not swap" appears in the H1, the box "Pint trap" and takeaways bullet 5 (`:15`).
- **Doorbell:** "eufy E340, $119.99 at Target" and "Ring $189.96 / $639.96" appear in the title, the lede, the box ("Price line", "3-year cost") and takeaways bullets 1 and 3 (`src/00-easy.html:7`, `:9`).
- **Humidifier:** "$26 to $130" and "HEV320B $49.95" appear in the title, the lede, the box and takeaways bullets 1 and 3 (`src/00-easy.html:16`, `:18`).

Box plus takeaways come to 1,569 / 1,376 / 1,650 px on a phone (plus the 480-px "What we checked" box on the humidifier post).

**Fix:** give each block one job.
- The lede gives the answer.
- The box gives the decision, the traps and the button.
- Key takeaways covers **only what the box does not**: who should buy something else, and the catch.

Concretely:
- **Delete** CREAMi takeaways bullets 1 and 5, doorbell bullet 1, and humidifier bullet 3.
- **Rename** "Key takeaways" to "Not the right fit? The other picks and the catch". Or keep the heading for readers who skim for it and only drop the bullets. The AI-citation value of the "Key takeaways" heading is a reason to keep it, so test the rename only (A/B list, test T4).
- Add to `daily/README.md` section 4, next to line 122: *"Key takeaways never repeats a line of the verdict box: no top-pick bullet, no price line, no trap the box already states."*

### MAJOR 3: "Jump to the comparison ↓" has the wrong label and the wrong target

Evidence (tap results in `shots/*-after-jump.png`; anchors from `brand/verdict-boxes.json`):
- **CREAMi** goes to `#compare`, the H2 "How do the CREAMi 7-in-1, XL, Deluxe and Scoop & Swirl compare, spec by spec?" The label is correct. The target is 14,669 px (17 phone screens) away.
- **Doorbell** goes to `#vp-table`. No anchor is set, so `scripts/verdict_box.py:37-42` falls back to the first table, which is the "If you… / Buy / Why / Or consider" picker table. On phones the stylesheet hides that table's header row (`.vp-grid thead{display:none}`), so the reader lands on a dark bar that reads "want recordings with no plan and no card", with no heading and no "If you…" (`shots/doorbell-mobile-after-jump.png`). The asset readers actually want here is `#cost`, "What does a video doorbell cost over three years?"
- **Humidifier** goes to `#math`, "How much does distilled water cost a month…". That is not a comparison. `#compare`, "Which humidifier is cheapest to run over three winters?", is the comparison.

**Fix:** a per-post label and an H2 target. In `brand/verdict-boxes.json`, add `"jump"`:

```json
"2026-11-ninja-creami-vs-deluxe-vs-swirl": { …, "anchor": "compare", "jump": "Compare all 4 side by side" },
"2026-11-video-doorbells-without-a-subscription": { …, "anchor": "cost", "jump": "See all 7 three-year totals" },
"2026-12-humidifier-distilled-water-monthly-cost": { …, "anchor": "compare", "jump": "Compare 5 humidifiers' 3-winter cost" }
```

In `scripts/verdict_box.py`:
- Line 30: use `esc(c.get("jump", "Jump to the comparison"))` + " ↓".
- Line 37: change the fallback from the first table (`vp-table`) to the H2 that comes before it, because a table with a hidden header row is a bad landing spot.
- Add one CSS rule to the shared STYLE (`scripts/assemble_post.py:24`) so headings never land flush against the top edge:

```css
.vp-post h2[id]{scroll-margin-top:14px}
```

### MAJOR 4: The owner's "Verify Before You Buy" footer box and "5-Minute Price Check Tool" line (OWNER-PROPOSALS A, B)

**Do not apply as written.**

1. **The line after the verdict box** ("Before clicking Buy, run the model number through our 5-Minute Deal & Price Check Tool") sits between the reader and the only paid button, and tells them not to press it yet. It sends them to a hub page, and the readers it takes there do not come back to this post's button. Two of the claims are also wrong for what the hub is: it is a page of dated entries, not a "tool", and "5-minute" adds felt effort. Each post already carries its own price-check card on the page: `#pc-ninja-creami-nc301`, `#pc-eufy-e340`, `#pc-honeywell-hev320b`, under the `#price-check` H2.
2. **A shared footer box** with Recall Check, Price Check and the Toon page would sit after the buy box (phone y≈45,000), "More guides", the Pinterest block, Follow, the second disclosure and the favorites link. That is about 97% of page depth, on a 53,000 to 56,000 px page, where almost nobody reads. Price Check and Recall Check are already in the "Guides:" strip at the top of every post. The Toon page is entertainment, not verification, and putting it under "Verify" makes the brand look less serious.

**Instead (contextual, no extra box):**
- In the box, the price line links to the post's **own** price-check card on the same page. That costs no extra section, and the reader stays on the page:

```html
<li><strong>Price:</strong> $199.99 at Target, Best Buy and Walmart (November 30, 2026). <a href="#pc-ninja-creami-nc301" style="color:#1B2A41;text-decoration:underline;">Is that a good price? ↓</a></li>
```

- In the buy box, add one line under the model numbers (it would come from `buy_box()` in `scripts/assemble_post.py:291`). Recall Check is the one hub link that adds safety value at the moment of purchase:

```html
<p style="font-size:14px;color:#555;margin:.6em 0 0;">Before you order: match the model number on the listing, and see <a href="/p/recall-check.html">Recall Check</a> for open recalls.</p>
```

- Toon: keep the existing "All episodes" link by the comic. No footer link is needed.
- If the owner still wants the hub box, put it **inside the existing Follow block**, as one row: "Weekly: Price Check · Recall Check". The Follow block is where returning-reader actions already live.

### MAJOR 5: Clicks cannot be attributed, so nothing can be tested

Evidence: `grep -rhoE "tag=[a-z0-9-]+" posts/*/post.html` gives 802 links, all `tag=verdictpicks-20`. `scripts/check_post.py:61` hard-codes that tag, and `scripts/daily_post.py:18` sets `TAG = "verdictpicks-20"`.

**Fix:**
- **Owner:** in Associates Central, under Manage Tracking IDs, create placement IDs, for example `vpbox-20` (the verdict box), `vpbuy-20` (the buy box) and `vptext-20` (in-text links). Amazon assigns the suffix, and multiple IDs per account are allowed.
- **Code:** `verdict_box.py` rewrites the tag on the box CTA:

```python
amazon = re.sub(r"tag=[\w-]+", "tag=" + cfg.get("tag", "vpbox-20"), amazon)
```

- **Check:** `check_post.py:61` accepts any of the account's own IDs:

```python
TAGS = ("verdictpicks-20", "vpbox-20", "vpbuy-20", "vptext-20")
tagged = sum(any(f"tag={t}" in a for t in TAGS) for a in amazon)
```

After that, the Associates "Tracking ID" report shows box clicks and orders against buy-box clicks per day, with no cookies or analytics script needed.

### MAJOR 6: The doorbell post loads 1 MB of YouTube before anyone taps play

Evidence: www.youtube.com accounts for 1,051,983 bytes of the doorbell post's 4.47 MB (phone) and 1.14 MB on desktop. The Short iframe at y=323 has `loading="lazy"` (`scripts/publish_blogger.py:510`), but it is in the first screen, so it loads at once. The other two posts have no top Short, and their totals contain no youtube.com bytes.

**Fix:** MAJOR 1(c) moves it below the box and takeaways, which helps. The full fix is a click-to-load facade. It works in a Blogger post body because inline `onclick` is kept:

```html
<div id="vp-toon-short" style="margin:0 0 1.2em;text-align:center;">
  <button type="button" aria-label="Play Verdict Picks Toon Ep.3"
    onclick="this.outerHTML='<iframe src=&quot;https://www.youtube.com/embed/BHhCXHFNCfo?rel=0&amp;autoplay=1&quot; title=&quot;Verdict Picks Toon Ep.3&quot; style=&quot;display:block;width:100%;max-width:340px;aspect-ratio:9/16;margin:0 auto;border:0;border-radius:12px;&quot; allow=&quot;autoplay; encrypted-media; picture-in-picture; web-share&quot; allowfullscreen></iframe>'"
    style="position:relative;display:block;width:100%;max-width:340px;aspect-ratio:9/16;margin:0 auto;padding:0;border:0;border-radius:12px;background:#000 url(https://i.ytimg.com/vi/BHhCXHFNCfo/hq2.jpg) center/cover;cursor:pointer;">
    <span style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:68px;height:48px;border-radius:12px;background:#FF0033;color:#fff;font-size:26px;line-height:48px;">▶</span>
  </button>
  <p>…caption and links as today…</p>
</div>
```

Trade-off: Google's video indexing prefers the embed to be in the page HTML. Keep the VideoObject JSON-LD, and run this as test T6 on the doorbell post only, comparing Search Console's video report for 4 weeks before and after.

### MINOR 7: Tap targets and false affordances

Fixes, all in the shared STYLE (`scripts/assemble_post.py:24`), except the last one:

```css
/* nav strips and the Short's links: 44-px rows */
.vp-post .vp-nav a,#vp-toon-short p a{display:inline-block;padding:13px 2px}
/* Skip-to-buy-box becomes a real control */
.vp-post .vp-key a[href="#buy-box"]{display:inline-block;padding:12px 0;min-height:44px}
/* phone: full-width box buttons for the thumb */
@media (max-width:640px){.vp-post .vp-verdict .vp-vbtn{display:block;width:100%;text-align:center;box-sizing:border-box}}
```

The pick name (`verdict_box.py:26`, `color:#1E8E5A`) looks like the site's Amazon text links: the same green, from STYLE's `.vp-post p a[href*="amazon.com"]` rule. Readers tap it and nothing happens. Pick one:
- **(a)** Make it a real link to the same URL with `rel="nofollow sponsored noopener"`. This is a common CTR gain, but it is a second paid link, so the disclosure must already sit above it. Test T3.
- **(b)** Keep it as plain text and change it to `#157A4B` (5.1:1) without the green link look.

### MINOR 8: The favorites link (`scripts/publish_blogger.py:477-486`)

Wording, size (321×48) and `rel` are fine. It renders at y=51,554 to 54,710 on phones (97.3 to 97.5% of page depth), alone, under the second Associates disclosure and above the labels and comments (`shots/*-mobile-end-favorites.png`).
- **Move** it into the Follow block (`follow_block()`, `scripts/assemble_post.py:370`) as the first button, with the same button style as "Follow on Blogger / RSS feed / YouTube". That block is where readers decide to come back.
- **Add one honest helper line** under the button: `<span style="display:block;font-size:13px;color:#555;margin-top:6px;">Google shows sources you favorite more often in search.</span>` This follows `research/search-ai-visibility-2026-12.md:174`. If the owner's once-only check of the deeplink (same file, line 185) fails, remove the line.
- `favorites_line()` puts the link before the **last** `</div>` (`publish_blogger.py:485`), which today is the end of the post wrapper. A later change to the footer would silently move it. Insert it after `<!--/FOLLOW-->` or the follow block's own `</div>` instead.

### MINOR 9: Smaller copy and layout points

- The **"What we checked" box sits between the verdict box and Key takeaways** on the humidifier post. `verdict_box.py:44` finds the first `<div class="vp-key"`, and on that post that is the methods box. The resulting order (verdict, then method, then takeaways) actually reads well, but the docstring (line 9) and README line 122 say "above Key takeaways". Either match on the "Key takeaways" text, or change the doc to say "above the first key box".
- **Humidifier CTA → Amazon search page.** The card has no two-source ASIN, so per README line 12 it is a `/s?k=` link. "See today's price" then lands on a results page. Use the label "Find the HEV320B on Amazon →" when the CTA is a search URL. Code: `label = "See today's price on Amazon →" if "/dp/" in amazon else f"Find the {c.get('short', 'model')} on Amazon →"`.
- **Phone header:** the Blogger description takes 5 lines (about 164 px) on every phone page. It says "thousands of owner reviews distilled" and "products Americans search for most on Amazon", which nobody has counted (OWNER-PROPOSALS D flags the same kind of claim). Shorten it in Blogger → Settings → Description to: *"Buying guides with dated prices, the model-number traps and one clear verdict."* This saves about 80 px per page and drops the unverified count.
- **Desktop LCP is the theme photo** (229 KB). In Blogger → Theme → Customize → Background, choose a solid colour or a smaller image. 5 to 9 s throttled drops to the text LCP of about 0.4 s.
- **"I" against "we":** the byline says "as an Amazon Associate **I** earn". The box says "Verdict Picks earns". Use one voice in both. The box version is fine.

---

## 4. The proposed box (exact HTML and copy)

Design changes from today's `verdict_box.py:20-31`:
- Disclosure moves above the button.
- Each line is at most about 16 words. The "Price line" label becomes "Price".
- The price line links to the in-page price-check card.
- Per-post jump label and anchor.
- The pick name is plain dark green (the link version is test T3).
- Padding goes from 18/20 to 14/16.
- Buttons are full width on phones.
- The placement tracking ID is set (MAJOR 5).

The phone box drops from 693 to about 560 px tall with the shorter copy.

Rendered for CREAMi. Every fact is from `brand/verdict-boxes.json` and the post. No Amazon price.

```html
<!--VERDICT-BOX--><div class="vp-verdict" style="background:#F7FAF8;border:2px solid #1B2A41;border-radius:12px;padding:14px 16px;margin:12px 0 18px;color:#1B2A41;">
<div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:4px 10px;margin-bottom:8px;">
<span style="background:#1B2A41;color:#fff;font-size:12px;font-weight:800;letter-spacing:1px;padding:4px 10px;border-radius:4px;text-transform:uppercase;">⚡ The 3-second verdict</span>
<span style="font-size:13px;color:#555;font-weight:600;">Prices checked November 30, 2026</span></div>
<p style="font-size:18px;line-height:1.45;font-weight:700;margin:0 0 10px;">Buy the <span style="color:#157A4B;">Ninja CREAMi 7-in-1 (NC301)</span> for one or two people: the cheapest machine with the cheapest pints.</p>
<ul style="margin:0 0 10px;padding-left:18px;font-size:15.5px;line-height:1.5;color:#333;">
<li style="margin-bottom:4px;"><strong>Price:</strong> $199.99 at Target, Best Buy and Walmart (November 30, 2026). <a href="#pc-ninja-creami-nc301" style="color:#1B2A41;">Is that a deal? ↓</a></li>
<li style="margin-bottom:4px;"><strong>Pint trap:</strong> 16-oz pints fit only the 7-in-1 family.</li>
<li><strong>Model-number trap:</strong> not Walmart's NC300WMWH, a 5-in-1 with no smoothie-bowl program.</li></ul>
<p style="font-size:12.5px;color:#555;margin:0 0 10px;">Paid link below: as an Amazon Associate, Verdict Picks earns from qualifying purchases. Not sponsored by any maker.</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;">
<a class="vp-vbtn" href="https://www.amazon.com/dp/B08QXB9BH5?tag=vpbox-20" target="_blank" rel="nofollow sponsored noopener" style="display:inline-block;background:#F59E0B;color:#1B2A41;font-size:16px;font-weight:800;text-decoration:none;padding:13px 20px;border-radius:8px;border:1px solid #D97706;">See today's price on Amazon →</a>
<a class="vp-vbtn" href="#compare" style="display:inline-block;background:#fff;color:#1B2A41;font-size:15px;font-weight:700;text-decoration:none;padding:12px 16px;border-radius:8px;border:1px solid #94A3B8;">Compare all 4 side by side ↓</a></div>
<p style="font-size:13px;color:#555;margin:10px 0 0;">We compared published tests, owner reviews at other stores and SharkNinja's manuals; we did not test the machines ourselves.</p></div><!--/VERDICT-BOX-->
```

The last line is the method and honesty sentence moved out of the lede (MAJOR 1a). It must come from the post's own wording.

Shorter lines for the other two boxes. Same facts, nothing new:

**Doorbell**
- Pick: "Buy the eufy Video Doorbell E340: it records to 8 GB built in, so there is no plan to pay."
- Price: "$119.99 at Target (November 11, 2026)." + `#pc-eufy-e340`
- 3-year cost: "eufy $119.99 in total. Ring with the cheapest plan: $189.96; with Ring Pro: $639.96."
- Model-number trap: "Model T8214111, not the E340 floodlight camera or the wired-only S330."
- Jump: `#cost`, "See all 7 three-year totals ↓".

**Humidifier**
- Pick: "Buy the Honeywell HEV320B (wick): it runs on tap water with no white dust, so you never buy distilled water."
- Price: "$49.95 at Honeywell's store, $52.99 at Sylvane (December 2, 2026)." + `#pc-honeywell-hev320b`
- Running cost: "Ultrasonic on distilled water: $26 to $130 a month. Wick models on tap water: about $4 to $16 a month in wicks."
- Model-number trap: "Get the black HEV320B; the white HEV320W is discontinued at Honeywell's store."
- CTA: "Find the HEV320B on Amazon →" (search link, MINOR 9). Jump: `#compare`, "Compare 5 humidifiers' 3-winter cost ↓".

`brand/verdict-boxes.json` would gain `"jump"`, `"pc"` (the price-check card id), `"short"` (the model for the search-link label) and optionally `"tag"`.

---

## 5. What to A/B later (and how, at about 350 views a week)

At about 350 views a week across about 48 posts, a classic 50/50 split on one post will never reach significance. Use **placement tracking IDs** (MAJOR 5) and **time-boxed before/after periods pooled across the 8 box posts**: 4 weeks each, the same weekdays, with Black Friday and Christmas weeks noted. The success metric is Associates **clicks and ordered items per 100 page views**, by tracking ID. Page views per post come from Blogger stats.

| # | Test | Variant | Why | Priority |
|---|---|---|---|---|
| T1 | Order (MAJOR 1 a+b) | box above nav and byline, short lede **vs** today | biggest expected effect: the button moves from screen 3.4 to 1.7 | 1 (ship, then measure before/after) |
| T2 | Secondary button | "Compare all 4 ↓" **vs** "Not for you? See the other picks ↓" (`#picks`) **vs** no secondary button | the jump may pull clicks away from the CTA, or keep unsure readers on the page | 2 |
| T3 | Pick name as a link | plain **vs** linked, with the same `vpbox-20` tag | a text link at the decision point is often clicked more than a button | 3 |
| T4 | Takeaways header | "Key takeaways" (deduplicated) **vs** "Not the right fit? The other picks and the catch" | scanners against AI-citation value; watch Search Console queries too | 4 |
| T5 | CTA copy | "See today's price on Amazon →" **vs** "Check the NC301 on Amazon →" (model number in the button) **vs** the owner's "Check Current Price on Amazon →" | a model number in the button reassures on posts about look-alike traps. No number or price ever goes in the button. | 5 |
| T6 | Short facade | doorbell post only: facade **vs** iframe | about 1 MB saved; watch Short views in YouTube Studio and Search Console's video report | 6 |
| T7 | Cover under the box on phones | (MAJOR 1d) | gets the box onto screen 1; check the home-page thumbnail and og:image first | 7 |
| T8 | Box label | "⚡ The 3-second verdict" **vs** "Our pick in one line" | the current label promises 3 seconds for a box of about 90 words | 8 |

Do not test the owner's "5-Minute Price Check Tool" line in the box (MAJOR 4). If it is wanted at all, test it in the buy box, after the decision.

---

## 6. What is good and should stay

- **Compliance is clean.** The box has no Amazon price, rating or count. Every price is dated and named by store (Target, Best Buy, Walmart, Honeywell, Sylvane, Home Depot). All Amazon links carry `nofollow sponsored noopener`. The byline disclosure precedes the first paid link, and the box repeats it. "Not sponsored" is accurate.
- **The traps** ("Not Walmart's NC300WMWH", "model T8214111", "the white HEV320W is discontinued") are the site's real edge, and the reason a reader trusts the button. Keep them in the box.
- **The primary CTA:** the amber button with dark text has 6.7:1 contrast, a 52-px tap height, a price-free label and an arrow. On desktop the button and the jump sit side by side and the box reads in one glance (`shots/humidifier-desktop-screen2.png`).
- **The box and its CTA point to the exact product:** CREAMi `B08QXB9BH5` (`research/asin-map-2026-11-30.json:2`) and eufy E340 `B0CD7NT4Y9` (`research/asin-map-2026-11-19.json:909`). Two-source ASIN evidence is behind both.
- **Layout is stable:** CLS 0 to 0.005, no horizontal scroll at 390 px (`scrollWidth` 390), and no sticky header covering jump targets.
- **The favorites link** is a proper 48-px button with Google's required "favorites" wording and no Google logo.
- **The data-driven script** (`verdict_box.py` plus `verdict-boxes.json`) is idempotent and keeps the box in one place. Every change above is a data or template edit, not a post rewrite.
