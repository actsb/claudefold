# Travel series plan: Georgia (the country) and Türkiye

Written December 16, 2026. Version 2, revised after the four-expert panel (`review/01` to `04`; what was changed and why: `review/05-response.md`). Dossiers: `cities/*.md`.

## What the owner asked for
City-by-city posts in English on Verdict Picks and English Shorts and long-forms on Prof H Lab, drawn from the owner's own Korean travel posts, scheduled so something goes up every day.

## The idea in one line
"We timed it." Every post and video is built on something guidebooks lack: our own photo timestamps (how long each sight really took), set beside prices and hours re-checked in December 2026, in dollars, for American readers.

## Fit with the site, and the risk
- Verdict Picks is a product-decision site; travel is a new topic and only 1 of 51 posts is indexed. Thirteen posts on a new topic could blur the focus.
- Mitigations: every post answers a decision ("is it worth it, how long, what does it cost, what is closed"), carries the label `Georgia and Türkiye Trip`, links only inside the travel set (the two hubs also link to the power-bank airline rules guide), and has no product links. No change to the routine, its queue, the hubs or the site menu.
- Travel posts go out only on days without a new product guide (Tue, Thu, Sat, Sun).

## Schedule (Eastern time; Korea time = ET + 14 h)
Posts 9:00 am ET (11:00 pm KST). Shorts 2:30 pm ET (4:30 am KST next day). Long-forms 12:30 pm ET (2:30 am KST next day).
The routine's own slots are 11:00 am and 6:00 pm (Shorts) and 10:00 am (season long-forms), so nothing overlaps.

| Date (ET) | Blog post | Video |
|---|---|---|
| Sat Dec 19 | 1. Georgia (Country) Winter Itinerary: 6 Days by Road | S01 A year without a visa, not a day without insurance |
| Sun Dec 20 | 2. Tbilisi, Georgia (Country): One Winter Day, Timed | S02 Under two hours of sights took nearly five |
| Mon Dec 21 | | S03 Narikala is closed inside. The view isn't |
| Tue Dec 22 | 3. Mtskheta Day Trip From Tbilisi: Jvari Costs and Timing | S04 Two rivers, two colors |
| Wed Dec 23 | | S05 The wine jars are under the floor |
| Thu Dec 24 | 4. Uplistsikhe, Georgia (Country): Is One Hour Enough? | S06 Nobody built this town. They carved it |
| Fri Dec 25 | | S07 One small country, two winters |
| Sat Dec 26 | 5. Prometheus Cave, Georgia (Country): Is the Boat Worth It? | S08 Pitch dark, then the cave turns red |
| Sun Dec 27 | 6. Batumi in Winter: Is Georgia's Black Sea City Worth It? | S09 Pick your fish: 41 minutes to the first dish |
| Mon Dec 28 | | S10 You don't leave this cave the way you came in |
| Tue Dec 29 | 7. Katskhi Pillar, Georgia (Country): Can You Climb It? | S11 First documented climb: 1944 |
| Wed Dec 30 | | LONG 1: Georgia (the country) in 6 winter days |
| Thu Dec 31 | 8. Turkey 6-Day Winter Itinerary: Real Bus Times and Rules | S12 Sixteen minutes after Ephesus, a fashion show |
| Fri Jan 1 | | S13 A ticket price for a museum with no building |
| Sat Jan 2 | 9. Cappadocia in Winter: Will the Balloons Fly? | S14 In February 2026 the balloons flew 8 days |
| Sun Jan 3 | 10. Is the Istanbul Museum Pass Worth It? Prices and Math | S15 The $113 pass: what it skips |
| Mon Jan 4 | | S16 Two palaces, two closing days |
| Tue Jan 5 | 11. Are the Ephesus Terrace Houses Worth the Extra Ticket? | S17 $16 more: worth it? |
| Wed Jan 6 | | S18 Cleopatra's sister? DNA says a boy |
| Thu Jan 7 | 12. Pamukkale in Winter: Are the Pools Dry? | S19 Shoes off, in winter, for 14 minutes |
| Fri Jan 8 | | S20 These balloons are not in Cappadocia |
| Sat Jan 9 | 13. Antalya in Winter: Is One Evening Enough? | S21 We never asked what this boat cost |
| Sun Jan 10 | | LONG 2: Turkey in 6 winter days by coach |

Total: 13 posts, 21 Shorts, 2 long-forms, 23 days with no gap.
Each country's route post goes first and is the hub. City posts link to their hub and to the previous stop. The hub links to the label page `Georgia and Türkiye Trip`, which lists new posts by itself, so nothing points at a page that is not live.

## Post format (700 to 1,000 words)
1. Answer in 40 to 60 words: verdict, our time, price, who should skip it.
2. Table: prices and hours, closed day, source; Türkiye also shows the price from April 1, 2027.
3. What is closed or changed.
4. Our time: one drawn bar chart, 3 to 4 of our photos, the line "This is a tour-group pace. Treat it as the minimum.", and what we did not do.
5. Getting there from the previous stop. US entry rules, flights and money only in the two hubs.
6. Mistakes to avoid.
No FAQ block, no FAQPage markup, no product links. Only the hubs link to a product guide (power-bank airline rules).

## Video format
- Shorts: 1080x1920, 22 to 32 seconds, 55 to 75 words. The first frame is a moving clip or the strongest photo. A new picture about every 2 seconds. At most three drawn cards. The last line runs back into the first. Place name first in the title.
- Long-forms: 1920x1080, about 7 minutes, cold open, chapters by day, route map, time bars, prices, "keep, skip, swap".
- Georgia uses our own moving clips in every Short that has them. Türkiye has no clips, so it uses drawn moving cards (calendar, ticket list, route line).
- Voice: one Gemini narrator, labeled as synthetic. Music is synthesized by our script.
- Opening, card types and order differ from video to video.

## Photos, privacy and wording
- Own photos and the videos made from them never go into this public repository. Blurred copies without EXIF go to Blogger's own storage.
- Only clips with no recognizable person. No children, worship, wedding, palace interiors, church frescoes or airport.
- Not shown as a main subject: Chronicle of Georgia, Mother of Georgia, Gabriadze tower, Ali and Nino, Alphabet Tower and other modern towers, astronomical clock, souvenir paintings. Wide city views only.
- No trip dates, years or clock times: durations and "winter".
- No politics in Türkiye; South Ossetia and Abkhazia are named only to repeat the State Department's "do not travel".
- Entry and insurance facts are reported with their official source and "check before you fly".

## Publishing method
- Blogger: a separate manifest `brand/travel-posts.json` and `scripts/travel_publish.py` create drafts and schedule them through the API, so the daily script cannot touch or duplicate them.
- YouTube: a separate record `shorts/travel-ids.json`; videos are uploaded private with `publishAt`. The daily scheduler reads only its own file.
- Quota: uploads and metadata first; caption tracks as the daily 10,000 units allow.

## Scheduled (read back from Blogger and YouTube on December 16, 2026)

### Posts

| US Eastern | Korea | Title | Address |
|---|---|---|---|
| Dec 19 09:00 | Dec 19 23:00 | Georgia (Country) Winter Itinerary: 6 Days by Road | https://acts39.blogspot.com/2026/12/georgia-country-winter-itinerary-6-days.html |
| Dec 20 09:00 | Dec 20 23:00 | Tbilisi, Georgia (Country): One Winter Day, Timed | https://acts39.blogspot.com/2026/12/tbilisi-georgia-country-one-winter-day.html |
| Dec 22 09:00 | Dec 22 23:00 | Mtskheta Day Trip From Tbilisi: Jvari Costs and Timing | https://acts39.blogspot.com/2026/12/mtskheta-day-trip-from-tbilisi-jvari.html |
| Dec 24 09:00 | Dec 24 23:00 | Uplistsikhe, Georgia (Country): Is One Hour Enough? | https://acts39.blogspot.com/2026/12/uplistsikhe-georgia-country-is-one-hour.html |
| Dec 26 09:00 | Dec 26 23:00 | Prometheus Cave, Georgia (Country): Is the Boat Worth It? | https://acts39.blogspot.com/2026/12/prometheus-cave-georgia-country-is-boat.html |
| Dec 27 09:00 | Dec 27 23:00 | Batumi in Winter: Is Georgia's Black Sea City Worth It? | https://acts39.blogspot.com/2026/12/batumi-in-winter-is-georgias-black-sea.html |
| Dec 29 09:00 | Dec 29 23:00 | Katskhi Pillar, Georgia (Country): Can You Climb It? | https://acts39.blogspot.com/2026/12/katskhi-pillar-georgia-country-can-you.html |
| Dec 31 09:00 | Dec 31 23:00 | Turkey 6-Day Winter Itinerary: Real Bus Times and Rules | https://acts39.blogspot.com/2026/12/turkey-6-day-winter-itinerary-real-bus.html |
| Jan 02 09:00 | Jan 02 23:00 | Cappadocia in Winter: Will the Balloons Fly? | https://acts39.blogspot.com/2027/01/cappadocia-in-winter-will-balloons-fly.html |
| Jan 03 09:00 | Jan 03 23:00 | Is the Istanbul Museum Pass Worth It? Prices and Math | https://acts39.blogspot.com/2027/01/is-istanbul-museum-pass-worth-it-prices.html |
| Jan 05 09:00 | Jan 05 23:00 | Are the Ephesus Terrace Houses Worth the Extra Ticket? | https://acts39.blogspot.com/2027/01/are-ephesus-terrace-houses-worth-extra.html |
| Jan 07 09:00 | Jan 07 23:00 | Pamukkale in Winter: Are the Pools Dry? | https://acts39.blogspot.com/2027/01/pamukkale-in-winter-are-pools-dry.html |
| Jan 09 09:00 | Jan 09 23:00 | Antalya in Winter: Is One Evening Enough? | https://acts39.blogspot.com/2027/01/antalya-in-winter-is-one-evening-enough.html |

### Videos

| US Eastern | Korea | Title | Video |
|---|---|---|---|
| Dec 19 14:30 | Dec 20 04:30 | Georgia (the Country): No Visa, but Insurance Required | `tJRAfse410c` (s01-georgia-insurance) |
| Dec 20 14:30 | Dec 21 04:30 | Tbilisi in One Day: 1 h 55 of Sights Took 4 h 51 | `2IJoLRj2KVY` (s02-tbilisi-timed) |
| Dec 21 14:30 | Dec 22 04:30 | Narikala Fortress Is Closed. The Tbilisi View Isn't | `PYBVkz59dAQ` (s03-narikala-view) |
| Dec 22 14:30 | Dec 23 04:30 | Jvari Monastery, Georgia: Two Rivers, Two Colors | `yPO7Kb2vQhw` (s04-jvari-rivers) |
| Dec 23 14:30 | Dec 24 04:30 | Georgian Qvevri Wine: The Jars Under the Floor | `PFCEzQ9TAgo` (s05-qvevri-floor) |
| Dec 24 14:30 | Dec 25 04:30 | Uplistsikhe Cave Town, Georgia: 50 Minutes, Timed | `Z9-AC0-m2Vg` (s06-uplistsikhe-carved) |
| Dec 25 14:30 | Dec 26 04:30 | Georgia (the Country) in Winter: Dry Tbilisi, Wet Batumi | `M4vdq2bBHLE` (s07-two-winters) |
| Dec 26 14:30 | Dec 27 04:30 | Prometheus Cave Tickets, Boat and Winter Hours | `p_OtScoL-So` (s08-prometheus-red) |
| Dec 27 14:30 | Dec 28 04:30 | Batumi Fish Market: 41 Minutes to the First Plate | `6XxilRe0xPg` (s09-batumi-fish) |
| Dec 28 14:30 | Dec 29 04:30 | Prometheus Cave: The Exit Is Not the Entrance | `D0us_qZV78s` (s10-cave-exit) |
| Dec 29 14:30 | Dec 30 04:30 | Katskhi Pillar, Georgia: Can You Climb It? | `mtfc_flQH7I` (s11-katskhi-1944) |
| Dec 30 12:30 | Dec 31 02:30 | Georgia (the Country) in 6 Winter Days: Where the Hours Went | `a8U013e7YgE` (long1-georgia) |
| Dec 31 14:30 | Jan 01 04:30 | Turkey Bus Tours: Ask About Shopping Stops | `x6UEeETB_XE` (s12-runway-stop) |
| Jan 01 14:30 | Jan 02 04:30 | Antalya Museum Is Gone. Its Ticket Price Isn't | `mtT1dI3WnNY` (s13-antalya-museum) |
| Jan 02 14:30 | Jan 03 04:30 | Cappadocia Balloons: 8 Flying Days in February 2026 | `-tB3rIjqEF4` (s14-balloon-days) |
| Jan 03 14:30 | Jan 04 04:30 | Istanbul MuseumPass: $113, and What It Skips | `Fg8VlB1CFVs` (s15-istanbul-pass) |
| Jan 04 14:30 | Jan 05 04:30 | Topkapi or Dolmabahçe? Check the Weekday First | `cPfRGy5wXwo` (s16-two-palaces) |
| Jan 05 14:30 | Jan 06 04:30 | Ephesus Terrace Houses: Worth $16 More? | `RaApWgsvPV8` (s17-terrace-houses) |
| Jan 06 14:30 | Jan 07 04:30 | Ephesus: "Cleopatra's Sister" Was a Boy | `LUgl328PYqo` (s18-ephesus-boy) |
| Jan 07 14:30 | Jan 08 04:30 | Pamukkale in Winter: 14 Minutes Barefoot | `DitcGUma3gg` (s19-pamukkale-barefoot) |
| Jan 08 14:30 | Jan 09 04:30 | Pamukkale Has Balloons Too | `wo6shIgKeAk` (s20-pamukkale-balloons) |
| Jan 09 14:30 | Jan 10 04:30 | Antalya Boat Tour: Ask These 3 Things First | `ayHDiYDwfro` (s21-antalya-boat) |
| Jan 10 12:30 | Jan 11 02:30 | Turkey in 6 Winter Days by Bus: We Timed the Tour | `4VETUzVf5p0` (long2-turkey) |

English caption files are on 11 of the 23 videos (daily API quota). The captions are also burned into every picture. The rest: `python scripts/travel_upload.py --captions <how many> en`, 400 units each, with the routine's 18:53 Korea run kept in mind.
