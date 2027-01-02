# Tasks for Claude in Chrome (the owner's own signed-in Chrome)

Blogger's API cannot change settings, layout or a post's search description, and this repository's cloud sessions cannot reach blogger.com at all. These tasks therefore run in the owner's own Chrome, where Blogger, Search Console and Pinterest are already signed in, through the **Claude in Chrome** extension.

**How to start (owner, once):**
1. Install the extension: Chrome Web Store → search "Claude" (publisher: Anthropic) → **Add to Chrome** → pin it → sign in with the same Claude account.
2. Open a Claude conversation that has Claude in Chrome turned on: the Claude desktop app, claude.ai, or the Chrome side panel. In a Claude Code conversation, use the **+** menu in the message box: if it offers your computer or browser, pick it before sending.
3. Send: *"Open https://github.com/actsb/claudefold/blob/claude/sharp-lovelace-n7vhzq/daily/chrome-tasks.md and do the tasks marked 'now', one by one. Ask me before anything marked 'ask first'. Report what you changed."*
4. Allow the sites it asks for (blogger.com, search.google.com, bing.com, pinterest.com).

**Rules for the Claude session doing this:** work in new tabs; never change the blog's theme HTML, delete anything, or touch payment, tax or account-security pages; stop and ask when a page looks different from these steps; after each task, tick it here only by telling the owner (this file is updated from the repository side).

---

## 0. Archive and search pages out of Google (now, 2 minutes; added 2026-10-29)
Blogger's monthly and yearly archive pages (/2026/10/, /2026/) are open to Google with no noindex: thin pages that only repeat post openings.
blogger.com → **Settings** → **Crawlers and indexing** → turn on **Enable custom robots header tags** →
- **Home page tags**: `all` only.
- **Archive and search page tags**: `noindex` (and `noodp` if offered); untick `all`.
- **Post and page tags**: `all` only.
→ **Save**. Do not turn on "Enable custom robots.txt".

## 0b. Turn on search descriptions (now, before task 1)
blogger.com → **Settings** → **Meta tags** → **Enable search description** on. Without it the post editor shows no Search description box.

## 1. Search descriptions (now)
For every post in https://github.com/actsb/claudefold/blob/claude/sharp-lovelace-n7vhzq/daily/search-descriptions.md:
blogger.com → **Posts** → open the post (match the title) → right-hand panel **Post settings → Search description** → paste the text from the list exactly → **Update** (top right). Do not change anything else in the post. Skip a post whose field already holds the same text.

## 1b. Blog-wide description texts (now)
The blog's own description texts still say the guides distill "thousands of Amazon reviews", which the guides no longer use (Amazon's affiliate rules). The blog-wide search description is also what Blogger shows as the share text for pages without their own.
1. blogger.com → **Settings** → **Meta tags** → **Search description** (the blog-wide one) → replace with: `Verdict Picks compares every brand, distills lab tests and owner reports, and tells you which product to buy for your home, budget and needs.` → **Save**.
2. **Settings** → **Basic** → **Description** → replace with: `Deep-dive buying guides for the products Americans shop for most: every brand compared, lab tests and owner reports distilled, one clear verdict.` → **Save**.

## 2. Navigation shows every trust page (now)
blogger.com → **Layout** → the **Pages** gadget (top navigation) → **Edit** → tick: About Verdict Picks, How We Rank Products, Affiliate Disclosure, Privacy & Cookie Policy, Contact Us, and the category hubs (Robot Vacuums, Wireless Earbuds, Smart Glasses, Power Stations, Best Sellers) → **Save**.
Also tick **Price Check** and **Recall Check** (added 2026-10-29).

## 3. Search Console and sitemaps (now; the Korean step-by-step with the request-indexing order is daily/search-console-bing.md)
1. https://search.google.com/search-console → property **https://acts39.blogspot.com/** (add it as a URL-prefix property if it is missing; Blogger blogs owned by the same Google account usually verify automatically).
2. **Sitemaps** → submit `sitemap.xml` and `sitemap-pages.xml`.
3. **URL inspection** → request indexing for the five newest posts in the description list (the daily quota is small; do not repeat for the same URL).

## 4. Bing Webmaster Tools (now)
https://www.bing.com/webmasters → sign in → **Import from Google Search Console** → choose acts39.blogspot.com → import (this brings the sitemaps too).

## 5. Pinterest without the API (ask first)
Only if the owner has a Pinterest business account: Pinterest **Settings → Bulk create Pins → Auto-publish** → RSS `https://acts39.blogspot.com/feeds/posts/default?alt=rss` → board **Best of Amazon 2026** → save. (Turn it off once the API automation in daily/pinterest-setup.md is live.)

## 6. Crawl settings check (check now; change only with the owner's OK)
1. robots.txt: leave it as it is. Search Console reports it as valid (October 5), and a missing robots.txt means "no restrictions" to Google.
2. blogger.com → **Settings**: **Privacy → Visible to search engines** is on; **Permissions → Reader access** is Public; **HTTPS → HTTPS redirect** is on; **Crawlers and indexing → Enable custom robots.txt** is off.
3. Same section → **Enable custom robots header tags**. The recommended values: home page `all`; archive and search pages `noindex`; posts and pages `all`; never `nosnippet`. Report what is set now; change it only after the owner says yes.
4. Open any post, View page source (Ctrl+U), search for `max-image-preview`. If it is missing, tell the owner; the line `<meta content='max-image-preview:large' name='robots'/>` goes right after `<head>` in Theme → Edit HTML, which the owner does (theme HTML is off-limits for this session).

## 7. Amazon disclosure in the footer (now)
blogger.com → **Layout** → in the footer (or the sidebar) **Add a Gadget** → **Text** → leave the title empty → content: `As an Amazon Associate I earn from qualifying purchases.` → **Save** → **Save arrangement** if shown. Skip if a gadget with this sentence already exists.

## 8. Google AdSense: connect the existing account (ask first; after tasks 0-2, mid-November 2026)
The owner already has an AdSense account (publisher pub-2877545320607107, used by profhlab.com). AdSense allows one account per person, so **never open a second account**. blogger.com → **Earnings** → connect AdSense with the same Google account that owns that publisher ID (if Blogger offers only "Sign up", stop and ask: the owner may need to add the site at adsense.google.com → Sites instead). Do not turn on custom ads.txt. Name, address, tax and payment screens are the owner's to fill in.

## 9. Amazon Associates account check (view only; ask before any change)
https://affiliate-program.amazon.com → **Account Settings** → **Edit Your Website and Mobile App List**: report whether `https://acts39.blogspot.com` and the full Pinterest profile URL are listed. Adding a missing one is a change: ask first. Also report the account's sign-up date (for the 180-day, three-sale deadline) if the home page shows it. Do not open the tax or payment pages; the owner does those.

> **보류 (운영자 결정, 2026-12-05):** 아래 YouTube 업로드 10~14번(ep8~ep17, 시즌 2)은 Studio에서 올리지 마세요. API 키가 2026-12-05에 저장되어 Claude가 `scripts/youtube_schedule.py`로 하루 한 편씩 비공개 예약 업로드합니다(시즌 2는 `LIigQEAgJ8s`로 업로드됨). Studio에서 따로 올리면 같은 영상이 두 번 올라갑니다. 재생목록·관련 동영상·고정 댓글만 업로드 뒤 Studio 할 일로 남습니다.

## 10. YouTube: Verdict Picks Toon ep8-ep13 Shorts and the Season 2 long-form (built 2026-11-30)
Seven public uploads to Prof H Lab with 11-language titles, descriptions, tags, subtitles and thumbnails, then the playlist, the related video and the pinned comments. Everything (files, settings, comment text) is in `daily/youtube-upload-2026-11-30.md`. Report the seven video IDs.
**Update 2026-12-05:** ep8 (VkU4TCJnXkc) and Season 2 (LIigQEAgJ8s) are already uploaded by the API scheduler; do not upload them in Studio. The scheduler uploads the rest two a day; only the Studio items in task 15 remain for them.

## 11. YouTube: Verdict Picks Toon ep14 Short (built 2026-12-01)
The cloud run had no `YOUTUBE_*` variables, so this Short waits for Studio.
* **Files** (branch `claude/sharp-lovelace-n7vhzq`): `shorts/ep14.mp4` (1080x1920, 39 s), thumbnail `shorts/ep14-thumb.jpg`, subtitles `shorts/ep14.<lang>.srt` (en, es, pt, fr, de, ja, ko, zh-Hans, hi, id, vi), titles, descriptions and tags per language in `shorts/ep14-youtube.json`.
* **Title (English):** Grandma's Tracker Won't Talk to My Phone?! 🔑 | Verdict Picks Toon Ep.14 #Shorts
* **Visibility:** Public; not made for kids; altered/synthetic content: yes (AI art); no paid promotion.
* **Playlist:** Verdict Picks Toon.
* **Related video:** the Season 2 long-form once it is uploaded (task 10); until then the Season 1 video https://youtu.be/VXqBhjOERLk.
* **Pinned comment (Prof H Lab):** `Full review, today's price and the safety check: https://acts39.blogspot.com/2026/09/apple-airtag-2-review-2026.html`
* **Report** the video ID; it goes into `shorts/youtube-ids.json` under `ep14`, then the AirTag post and the Toon page are republished.

## 12. YouTube: Verdict Picks Toon ep15 Short (built 2026-12-02)
The cloud run had no `YOUTUBE_*` variables, so this Short waits for Studio.
* **Files** (branch `claude/sharp-lovelace-n7vhzq`): `shorts/ep15.mp4` (1080x1920, 42 s), thumbnail `shorts/ep15-thumb.jpg`, subtitles `shorts/ep15.<lang>.srt` (en, es, pt, fr, de, ja, ko, zh-Hans, hi, id, vi), titles, descriptions and tags per language in `shorts/ep15-youtube.json`.
* **Title (English):** $130 a Month for Humidifier WATER? Grandma's Snowy Bookshelf 💧 | Verdict Picks Toon Ep.15 #Shorts
* **Visibility:** Public; not made for kids; altered/synthetic content: yes (AI art); no paid promotion.
* **Playlist:** Verdict Picks Toon.
* **Related video:** the Season 2 long-form once it is uploaded (task 10); until then the Season 1 video https://youtu.be/VXqBhjOERLk.
* **Pinned comment (Prof H Lab):** `Full review, today's price and the safety check: https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html`
* **Report** the video ID; it goes into `shorts/youtube-ids.json` under `ep15`, then the humidifier post and the Toon page are republished.

## 13. YouTube: Verdict Picks Toon ep16 Short (built 2026-12-03)
The cloud run had no `YOUTUBE_*` variables, so this Short waits for Studio.
* **Files** (branch `claude/sharp-lovelace-n7vhzq`): `shorts/ep16.mp4` (1080x1920, 36 s), thumbnail `shorts/ep16-thumb.jpg`, subtitles `shorts/ep16.<lang>.srt` (en, es, pt, fr, de, ja, ko, zh-Hans, hi, id, vi), titles, descriptions and tags per language in `shorts/ep16-youtube.json`.
* **Title (English):** My Water Tastes Like a BASEMENT?! The Ring Under the Lid 💧 | Verdict Picks Toon Ep.16 #Shorts
* **Visibility:** Public; not made for kids; altered/synthetic content: yes (AI art); no paid promotion.
* **Playlist:** Verdict Picks Toon.
* **Related video:** the Season 2 long-form once it is uploaded (task 10); until then the Season 1 video https://youtu.be/VXqBhjOERLk.
* **Pinned comment (Prof H Lab):** `Full review, today's price and the safety check: https://acts39.blogspot.com/2026/09/owala-freesip-review-2026.html`
* **Report** the video ID; it goes into `shorts/youtube-ids.json` under `ep16`, then the Owala post and the Toon page are republished.

## 14. YouTube: Verdict Picks Toon ep17 Short (built 2026-12-04)
The cloud run had no `YOUTUBE_*` variables, so this Short waits for Studio.
* **Files** (branch `claude/sharp-lovelace-n7vhzq`): `shorts/ep17.mp4` (1080x1920, 43 s), thumbnail `shorts/ep17-thumb.jpg`, subtitles `shorts/ep17.<lang>.srt` (en, es, pt, fr, de, ja, ko, zh-Hans, hi, id, vi), titles, descriptions and tags per language in `shorts/ep17-youtube.json`.
* **Title (English):** 10,000 Lux... From HOW Far? Grandma's Light Box Question ☀️ | Verdict Picks Toon Ep.17 #Shorts
* **Visibility:** Public; not made for kids; altered/synthetic content: yes (AI art); no paid promotion.
* **Playlist:** Verdict Picks Toon.
* **Related video:** the Season 2 long-form once it is uploaded (task 10); until then the Season 1 video https://youtu.be/VXqBhjOERLk.
* **Pinned comment (Prof H Lab):** `Full review, today's price and what to ask your doctor first: https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html`
* **Report** the video ID; it goes into `shorts/youtube-ids.json` under `ep17`, then the SAD lamp post and the Toon page are republished.

## 15. YouTube Studio items for the scheduled uploads of 2026-12-05 (now; no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are already set. Do not upload them again.
* **Season 2 long-form** https://youtu.be/LIigQEAgJ8s, publishes Dec 6, 2026 10:00 New York (11 subtitle tracks set).
  * Playlist: Verdict Picks Toon. (It is the related video of ep8-ep13; no pinned comment needed.)
* **ep4** https://youtu.be/rnDGqxQQ50g, "30,000 Pa?! The Biggest Number on the Robot Vacuum Box", publishes Dec 6, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 1 https://youtu.be/VXqBhjOERLk (ep4 is not in a season yet).
  * Pinned comment (Prof H Lab): `Full review, the clearance check and three-year running costs: https://acts39.blogspot.com/2026/09/best-robot-vacuums-2026_0205504732.html`
* **ep8** https://youtu.be/VkU4TCJnXkc, "Grandma's Hand Warmer Was on the Recall List", publishes Dec 6, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full review, today's price and the safety check: https://acts39.blogspot.com/2026/11/rechargeable-hand-warmer-recalls-2026.html`


## 16. YouTube Studio items for the scheduled uploads of 2026-12-06 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are already set. Do not upload them again. (ep12-ep18, including ep17 in task 14 and the new ep18, will be uploaded by the scheduler two a day: do not upload them in Studio.)
* **ep9** https://youtu.be/GEEk9U4Z7QQ (replaced Dec 7 with the new-plan version; the old cT57xj7Co0o is deleted), "Buying AirPods for Grandma? Check Her Phone First", publishes Dec 7, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full review, today's price and which phone each pair suits: https://acts39.blogspot.com/2026/09/best-wireless-earbuds-2026.html`
* **ep10** https://youtu.be/6Kfjjnqk-ME (replaced Dec 7; the old 6t5WySVTpnM is deleted), "Smallest KitchenAid, Bigger Price? Check the Bowl", publishes Dec 7, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full comparison, today's price and the bowl-size check: https://acts39.blogspot.com/2026/11/kitchenaid-classic-vs-artisan-vs-mini.html`

## 17. YouTube Studio items for the scheduled uploads of 2026-12-07 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags and thumbnails are set (ep13's vi subtitle and thumbnail finish in the next run after the quota reset: do not upload it again).
* **ep12** https://youtu.be/2Yn9TEoW_o0, "\"Smart Glasses\" Means 3 Different Things 🕶️ Ray-Ban Meta vs Xreal", publishes Dec 8, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full review, today's price and which kind of smart glasses fits you: https://acts39.blogspot.com/2026/09/best-smart-glasses-2026.html`
* **ep13** https://youtu.be/t1Vaft_hZCc, "Ninja CREAMi: Most Programs ≠ Best Pick. Count the Pints 🍦", publishes Dec 8, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full comparison, today's price and the pint-size check: https://acts39.blogspot.com/2026/11/ninja-creami-vs-deluxe-vs-swirl-2026.html`

## 18. YouTube Studio items for the scheduled upload of 2026-12-08 (no API for these)
The scheduler uploaded this private with a scheduled publish time; title, 10 translations, tags, 6 subtitle tracks and thumbnail are set. Do not upload it again. (ep13's subtitles and thumbnail were finished by the same run.)
* **ep14** https://youtu.be/ik_gU0cMJOA, "AirTag + Android Phone? Grandma's Key Tracker Problem 🔑", publishes Dec 9, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full review, today's price and which tracker fits your phone: https://acts39.blogspot.com/2026/09/apple-airtag-2-review-2026.html`


## 19. YouTube Studio items for the scheduled uploads of 2026-12-09 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are set. Do not upload them again.
* **ep15** https://youtu.be/fDooYKKhqss, "Humidifier White Dust? It's Your Tap Water 💧", publishes Dec 10, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full guide, the monthly water cost and the white-dust fix: https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html`
* **ep16** https://youtu.be/uldH1SML-AM, "Owala Tastes Like a Basement? Pull This Ring 💧", publishes Dec 10, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full review, today's price and how to clean the lid: https://acts39.blogspot.com/2026/09/owala-freesip-review-2026.html`

## 20. YouTube Studio items for the scheduled uploads of 2026-12-10 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are set. Do not upload them again.
* **ep17** https://youtu.be/rix41TkD4uw, "10,000 Lux From HOW Far? The SAD Lamp Box Trap ☀️", publishes Dec 11, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full guide, today's price and the 10,000-lux distance check: https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html`
* **ep18** https://youtu.be/CXsMdMASIFQ, "Bissell Little Green 1400B or 3369? Same Name, Different Machine 🐶", publishes Dec 11, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 2 https://youtu.be/LIigQEAgJ8s.
  * Pinned comment (Prof H Lab): `Full review, today's price and which Little Green you're buying: https://acts39.blogspot.com/2026/09/bissell-little-green-review-2026.html`

## 21. YouTube Studio items for the scheduled uploads of 2026-12-11 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, subtitles (11 tracks for the long-form, 6 for the Short) and thumbnails are set. Do not upload them again.
* **season3** https://youtu.be/N7AyF8upJF8, "AirTag 2, Owala FreeSip, Bissell Little Green, Power Banks & More: Verdict Picks Toon Season 3" (19:10, episodes 4 and 14 to 22), publishes Dec 12, 2026 10:00 New York.
  * Playlist: Verdict Picks Toon.
  * Set it as the **related video** of each of its Shorts: ep4, ep14, ep15, ep16, ep17, ep18, ep19 (and ep20, ep21, ep22 once the scheduler uploads them).
  * Pinned comment (Prof H Lab): `Every guide in this season, with today's prices and the sources: https://acts39.blogspot.com/p/verdict-picks-toon.html`
* **ep19** https://youtu.be/s-MVc6-x9Gk, "Little Green vs Pet Pro vs CleanSlate: Which Spot Cleaner for Pet Accidents? 🐶", publishes Dec 12, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full comparison, today's prices and which spot cleaner fits your mess: https://acts39.blogspot.com/2026/12/little-green-vs-cleanslate-vs-spotclean.html`

## 22. YouTube Studio items for the scheduled uploads of 2026-12-12 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are set. Do not upload them again.
* **ep20** https://youtu.be/31UPv9zpH_Y, "Anker SOLIX C1000 Gen 2: Ice Storm Night Without a Gas Generator ⚡", publishes Dec 13, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full guide, today's prices and the usable watt-hours: https://acts39.blogspot.com/2026/09/best-portable-power-stations-2026.html`
* **ep21** https://youtu.be/At9B0xbg7L0, "Is Your Power Bank Recalled? Southwest Allows Just ONE 🔋✈️", publishes Dec 13, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full recall list and every airline's power bank rule: https://acts39.blogspot.com/2026/12/power-bank-recalls-and-airline-rules.html`

## 23. YouTube Studio items for the scheduled uploads of 2026-12-13 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are set. Do not upload them again.
* **ep22** https://youtu.be/GKubfVeCeQo, "ChomChom Roller vs Sticky Rollers: Dog Hair Gone Before Guests Arrive 🐶", publishes Dec 14, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full guide, today's prices and what fails first: https://acts39.blogspot.com/2026/09/best-pet-products-on-amazon-2026.html`
* **ep23** https://youtu.be/z2ABCB084lA, "Pro Plan vs Blue Buffalo vs Kirkland: Dog Food Per Pound Is the Wrong Number 🐶", publishes Dec 14, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 4 once it is uploaded (due about Dec 17); until then Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full price-per-pound and per-calorie table: https://acts39.blogspot.com/2026/12/dog-food-price-per-pound-2026.html`

## 24. YouTube Studio items for the scheduled uploads of 2026-12-15 (no API for these)
The scheduler uploaded these private with a scheduled publish time; titles, 10 translations, tags, 6 subtitle tracks and thumbnails are set. Do not upload them again.
* **ep24** https://youtu.be/MgPJGjbJ8RM, "Rabbitgoo Harness, KONG Classic, Earth Rated Bags: The Dog Starter Kit That Lasts 🐶", publishes Dec 16, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 4 once it is uploaded (due about Dec 17); until then Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full guide, sizes, three-year cost and what fails first: https://acts39.blogspot.com/2026/09/best-value-dog-essentials-on-amazon-2026.html`
* **ep25** https://youtu.be/L9TaMXT8F5E, "Levoit Core 300-P: The 1,066 Sq Ft on the Box Is a Trap 🌬️", publishes Dec 16, 2026 18:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 4 once it is uploaded (due about Dec 17); until then Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full review, today's price and the three-year cost: https://acts39.blogspot.com/2026/09/levoit-core-300p-review-2026.html`

## 25. YouTube Studio items for the scheduled upload of 2026-12-16 (no API for these)
The scheduler uploaded this private with a scheduled publish time; title, 10 translations, tags, 6 subtitle tracks and the thumbnail are set. Do not upload it again.
* **ep26** https://youtu.be/DbTwSCpJy6M, "Bosch ICON vs Rain-X Latitude: Never Yank a Frozen Wiper Off the Glass ❄️", publishes Dec 17, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon. Related video: Season 4 once it is uploaded (due about Dec 17); until then Season 3 https://youtu.be/N7AyF8upJF8.
  * Pinned comment (Prof H Lab): `Full guide, cost per year and what fails first: https://acts39.blogspot.com/2026/12/winter-wiper-blades-2026.html`

## Pin the Prof H Lab comment (2026-12-05)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. season1 (https://youtu.be/VXqBhjOERLk)


## Pin the Prof H Lab comment (2026-12-12)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep8 (https://youtu.be/VkU4TCJnXkc), ep9 (https://youtu.be/GEEk9U4Z7QQ), ep10 (https://youtu.be/6Kfjjnqk-ME), ep12 (https://youtu.be/2Yn9TEoW_o0), ep13 (https://youtu.be/t1Vaft_hZCc), ep14 (https://youtu.be/ik_gU0cMJOA), ep15 (https://youtu.be/fDooYKKhqss), ep16 (https://youtu.be/uldH1SML-AM), ep17 (https://youtu.be/rix41TkD4uw), ep4 (https://youtu.be/rnDGqxQQ50g), ep18 (https://youtu.be/CXsMdMASIFQ), season2 (https://youtu.be/LIigQEAgJ8s)


## Pin the Prof H Lab comment (2026-12-13)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep19 (https://youtu.be/s-MVc6-x9Gk), season3 (https://youtu.be/N7AyF8upJF8)


## Pin the Prof H Lab comment (2026-12-15)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep20 (https://youtu.be/31UPv9zpH_Y), ep21 (https://youtu.be/At9B0xbg7L0), ep22 (https://youtu.be/GKubfVeCeQo), ep23 (https://youtu.be/z2ABCB084lA)


## Pin the Prof H Lab comment (2026-12-17)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep24 (https://youtu.be/MgPJGjbJ8RM), ep25 (https://youtu.be/L9TaMXT8F5E)

## 26. YouTube Studio items for the scheduled upload of 2026-12-17 (no API for these)
The scheduler uploaded Season 4 private with a scheduled publish time (Dec 18, 2026 10:00 New York), but setting its metadata failed: the English title was 109 characters (YouTube allows 100). The title is fixed in shorts/season4-youtube.json and the next run (Dec 18, 09:53 UTC) finishes the titles, translations, subtitles and thumbnail before it goes public. Do not upload it again. Short ep27 was not uploaded today; the next run uploads it.
* **season4** https://youtu.be/rFk8XLUMJWU, "3 Buying Traps: Air Purifier Sq Ft, Dog Food Per Pound, Harness by Weight | Verdict Picks Toon S4", publishes Dec 18, 2026 10:00 New York.
  * Playlist: Verdict Picks Toon.
  * Set it as the related video of ep25 (https://youtu.be/L9TaMXT8F5E), ep23 (https://youtu.be/z2ABCB084lA), ep24 (https://youtu.be/MgPJGjbJ8RM) and ep26 (https://youtu.be/DbTwSCpJy6M).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public.


## Pin the Prof H Lab comment (2026-12-18)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep26 (https://youtu.be/DbTwSCpJy6M)

## 27. YouTube Studio items for the scheduled uploads of 2026-12-18 (no API for these)
Season 4's titles, 11 translations, subtitles and thumbnail were finished today; it goes public Dec 18, 2026 10:00 New York. Short ep27 was uploaded private and publishes Dec 19, 2026 11:00 New York. Short ep28 (car batteries) is built and waits for the next run's upload.
* **ep27** https://youtu.be/CPY9mFKWiX8, "Bedsure Heated Throw: Read the Label Before You Plug It In 🔥", publishes Dec 19, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 4 (https://youtu.be/rFk8XLUMJWU).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-19)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. season4 (https://youtu.be/rFk8XLUMJWU)


## Pin the Prof H Lab comment (2026-12-20)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep27 (https://youtu.be/CPY9mFKWiX8)

## 28. YouTube Studio items for the scheduled upload of 2026-12-20 (no API for these)
Short ep29 was uploaded private and publishes Dec 21, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep29** https://youtu.be/Cv7nPGvbwwU, "O-Cedar Spin Mop: The Handle Folds Unless You Do This 🧹", publishes Dec 21, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 4 (https://youtu.be/rFk8XLUMJWU) until Season 5 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-21)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep28 (https://youtu.be/pumZRE83iXU)

## 29. YouTube Studio items for the scheduled upload of 2026-12-21 (no API for these)
Short ep30 was uploaded private and publishes Dec 22, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep30** https://youtu.be/h-aQ1xsFqTw, "NOCO GB40 Jump Starter: A Flat One Is Just a Brick 🔋❄️", publishes Dec 22, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 4 (https://youtu.be/rFk8XLUMJWU) until Season 5 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-22)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep29 (https://youtu.be/Cv7nPGvbwwU)

## 30. YouTube Studio items for the scheduled upload of 2026-12-22 (no API for these)
Short ep31 was uploaded private and publishes Dec 23, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep31** https://youtu.be/aL5kLTuM9XU, "Beckham Hotel Pillows: Fold Yours. If It Stays Folded, It's Done 😴", publishes Dec 23, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 4 (https://youtu.be/rFk8XLUMJWU) until Season 5 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-23)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep30 (https://youtu.be/h-aQ1xsFqTw)

## 31. YouTube Studio items for the scheduled uploads of 2026-12-23 (no API for these)
Season 5 and Short ep32 were uploaded private and publish Dec 24, 2026. No other video is waiting (ep11 stays on hold until the next deal event).
* **Season 5** https://youtu.be/0A86TuJhuT4, "3 Buying Traps: Frozen Wipers, Folding Mop, 36-Month Battery Warranty", publishes 10:00 New York.
  * Playlist: Verdict Picks Toon.
  * Set it as the related video of ep26 (https://youtube.com/shorts/DbTwSCpJy6M), ep28 (https://youtube.com/shorts/pumZRE83iXU), ep29 (https://youtube.com/shorts/Cv7nPGvbwwU) and of ep30, ep31 and ep32.
* **ep32** https://youtu.be/UVviXXdu5hQ, "LUXE NEO 185 Bidet: Knob Off Is NOT Water Off 💦", publishes 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 5 (https://youtu.be/0A86TuJhuT4).
* Pinned comments (Prof H Lab): posted automatically by youtube_comment.py once each video is public; then pin them.


## Pin the Prof H Lab comment (2026-12-24)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep31 (https://youtu.be/aL5kLTuM9XU)

## 32. YouTube Studio items for the scheduled upload of 2026-12-24 (no API for these)
Short ep33 was uploaded private and publishes Dec 25, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep33** https://youtu.be/cfSXUSt39bI, "Instant Pot Duo: Your 10-Minute Recipe Takes 80 ⏱️", publishes Dec 25, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 5 (https://youtu.be/0A86TuJhuT4) until Season 6 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-25)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep32 (https://youtu.be/UVviXXdu5hQ), season5 (https://youtu.be/0A86TuJhuT4)

## 33. YouTube Studio items for the scheduled upload of 2026-12-25 (no API for these)
Short ep34 was uploaded private and publishes Dec 26, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep34** https://youtu.be/tV9rRPatpZ0, "REDTIGER F7NP Dash Cam: It Can Erase Your Crash in 6 Hours 🚗💥", publishes Dec 26, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 5 (https://youtu.be/0A86TuJhuT4) until Season 6 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-26)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep33 (https://youtu.be/cfSXUSt39bI)


## Pin the Prof H Lab comment (2026-12-27)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep34 (https://youtu.be/tV9rRPatpZ0)

## 34. YouTube Studio items for the scheduled upload of 2026-12-27 (no API for these)
Short ep35 was uploaded private and publishes Dec 28, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep35** https://youtu.be/GFpKWW8Q23s, "Rubbermaid Brilliance 10-Piece: Same Name, Smaller Set! 🍲😱", publishes Dec 28, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 5 (https://youtu.be/0A86TuJhuT4) until Season 6 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## 35. YouTube Studio items for the scheduled upload of 2026-12-28 (no API for these)
Short ep36 was uploaded private and publishes Dec 29, 2026 11:00 New York. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep36** https://youtu.be/30EEBsxduoI, "Dreo Atom One Heater: It Won't Heat Your Room! 🥶🐶", publishes Dec 29, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 5 (https://youtu.be/0A86TuJhuT4) until Season 6 is up.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-29)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep35 (https://youtu.be/GFpKWW8Q23s)


## 36. YouTube Studio items for the scheduled uploads of 2026-12-29 (no API for these)
Season 6 and Short ep37 were uploaded private and publish Dec 30, 2026. No other video is waiting (ep11 stays on hold until the next deal event).
* **Season 6** https://youtu.be/BjAu3txKrm8, "3 Buying Traps: Dash Cam Erases Your Crash, Flat Jump Starter, Bidet Leak | Verdict Picks Toon S6", publishes Dec 30, 2026 10:00 New York.
  * Playlist: Verdict Picks Toon.
  * Once it is public, set it as the related video of ep30, ep32, ep34, ep35, ep36 and ep37.
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.
* **ep37** https://youtu.be/Hch5N_wyEOc, "Roborock Q7 M5+ & Curv 2 Flow: Your Robot Vacuum Can't Climb This! 🚪🤖", publishes Dec 30, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 6 (https://youtu.be/BjAu3txKrm8).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-30)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep36 (https://youtu.be/30EEBsxduoI)

## 37. YouTube Studio items for the scheduled upload of 2026-12-30 (no API for these)
Short ep38 was uploaded private and publishes Dec 31, 2026. No other video is waiting (ep11 stays on hold until the next deal event).
* **ep38** https://youtu.be/Gz3HE4XcZRQ, "AirPods Pro 3 & Sony WF-1000XM6: Why One Earbud Keeps Falling Out! 🎧🐶", publishes Dec 31, 2026 11:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 6 (https://youtu.be/BjAu3txKrm8).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2026-12-31)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep37 (https://youtu.be/Hch5N_wyEOc), season6 (https://youtu.be/BjAu3txKrm8)


## Short ep39 (2026-12-31)
Uploaded private with a publish time. Studio-only items:
* **ep39** https://youtu.be/3p_S0yXfc_E (replaced Jan 1 with the new title and cover; the old 7KwW6MnUUA0 is deleted), "Your Air Fryer Could Be on a Recall List 🍟 Cosori & Gourmia", publishes Jan 1, 2027 18:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 6 (https://youtu.be/BjAu3txKrm8).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2027-01-01)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep38 (https://youtu.be/Gz3HE4XcZRQ)

## Google Gemini credits are used up (2027-01-01): solved, calls work again on 2027-01-02
Every Gemini call answers HTTP 402, "Your prepayment credits are depleted". Comic art, moving panels, voices and translations need it, so no new Short can be built until credits are added at https://aistudio.google.com/billing. Short ep41 was finished without it: its ten translations were written in the daily session.

## Shorts ep40 and ep41 (2027-01-01)
Uploaded private with a publish time. No other video is waiting (ep11 stays on hold until the next deal event). Studio-only items:
* **ep40** https://youtu.be/1EibyxX4x3M, "Ray-Ban Meta Glasses: They Can Keep Your Voice for a Year! 🕶️🤫", publishes Jan 2, 2027 18:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 6 (https://youtu.be/BjAu3txKrm8).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.
* **ep41** https://youtu.be/ySTGhDPZyq8, "A $699 Litter Box Can Cost You $2,100! 🐱💸 Litter-Robot 4 vs PETKIT", publishes Jan 3, 2027 18:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 6 (https://youtu.be/BjAu3txKrm8).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.


## Pin the Prof H Lab comment (2027-01-02)
YouTube Studio → Comments → the Prof H Lab comment on each video → ⋮ → Pin. ep39 (https://youtu.be/3p_S0yXfc_E)

## Short ep42 (2027-01-02)
Uploaded private with a publish time. No other video is waiting (ep11 stays on hold until the next deal event). Studio-only items:
* **ep42** https://youtu.be/tJC99BmB7eU, "Your Heated Blanket Could Be a Fire Hazard! 🔥 JKMAX & OCTROT Recalls", publishes Jan 4, 2027 18:00 New York.
  * Playlist: Verdict Picks Toon.
  * Related video: Season 6 (https://youtu.be/BjAu3txKrm8).
  * Pinned comment (Prof H Lab): posted automatically by youtube_comment.py once it is public; then pin it.
