# US reader and search review

Checked December 16, 2026: about 20 web searches (not live Google ranks) and the live home page.

**Verdict:** right idea, too many posts too fast. Timing or fresh prices win clearly in 4 of 13 posts. Video, not Google, will likely bring the first readers.

## Findings

**BLOCKER 1. The museum pass is wrong in the Istanbul dossier and S12.** `cities/turkey-istanbul.md:64` puts the National Palaces outside the pass. The official page (https://muze.gov.tr/urun-detay?CatalogNo=WEB-MSP01-05-009) maps Topkapi, its Harem and Hagia Irene as valid.
- S12 becomes: "The $113 pass covers Topkapi. It skips Hagia Sophia."
- Math: Topkapi $54 + Archaeology $16 = $70, a loss. Adding Galata Tower ($32) and Turkish and Islamic Arts (€17, $18; secondary source) makes $120, a small win.

**MAJOR 2. Four travel posts a week break the site's own pace.** `daily/README.md:31` caps new guides at three a week because of poor indexing. 1 of 51 posts is indexed; 38 were never crawled (`daily/metrics/index-status-2026-12-14.md`). The home page shows seven posts, so four would be travel.
- Fix: two a week, Tuesday and Saturday, December 19 to January 30. Spread the 23 videos to match.
- Gate: inspect URLs after post 7. If none is crawled, run Türkiye at one a week.

**MAJOR 3. The `Travel` label is taken** by the AirTag and power-bank posts (`scripts/publish_blogger.py:62,401`). Use `Georgia and Türkiye Trip`.

**MAJOR 4. Publish each country post first,** as the hub. Order: 7, 1, 2, 3, 4, 5, 6, then 13, 9, 8, 11, 10, 12. S11 and S21 move with their posts.
- Name unpublished cities in plain text; add links in one edit at the end.
- City posts link to the country post and the previous stop. Only 7 and 13 link to a product guide (power-bank airline rules).

**MAJOR 5. Show both prices.** January readers book spring, so Türkiye tables need "Now" and "From April 1, 2027".

**MAJOR 6. Say whose pace it was.** Guides suggest 1.5 to 2.5 hours for Uplistsikhe and about 3 for Ephesus; we took 50 and 60 minutes. Print: "This is a tour-group pace. Treat it as the minimum." Never call 4 h 30 min the longest Türkiye leg: Antalya to Cappadocia is longer by road, and we did not time it.

**MINOR 7.** Cite Daily Sabah for balloon days (aviation authority data: https://www.dailysabah.com/life/fairy-chimneys-from-above-cappadocias-balloon-boom-continues/news). S14 should say "February 2026"; "that month" sounds like our trip.

## Where we win
- **Strong:** Uplistsikhe and Ephesus; Cappadocia (a seller blog says 55-65% flyable, the count is 17 days in 59); Pamukkale (a ranking page lists 20:00 closing and no 2027 price; official is 18:00 and €35 is published).
- **Good:** Mtskheta (GoTrip still suggests the train); Prometheus (boat quoted at 20 or 30 GEL).
- **Weak:** Katskhi (CNN, Wikipedia), Istanbul, Tbilisi, Batumi, Antalya and the country posts (Wander-Lush).

## Titles, queries, H2s, descriptions
Publish titles unchanged. They say "Turkey" because Americans type it.

| # | Title | Primary query | Question H2s | Search description |
|---|---|---|---|---|
| 1 | Tbilisi, Georgia (Country): One Winter Day, Timed | Tbilisi one day itinerary winter | Is one day enough for Tbilisi? · Is Narikala Fortress open? | We timed a winter day in Georgia's capital: 1 h 55 min at the sights, 4 h 51 min in all. What's free, what's closed, and cable car fares. |
| 2 | Mtskheta Day Trip From Tbilisi: Jvari Costs and Timing | Mtskheta day trip from Tbilisi | Does the bus go to Jvari Monastery? · What should you wear in the churches? | Jvari took us 21 minutes, old Mtskheta 3 h 39 min. Current bus and taxi fares from Tbilisi, and why the cheap bus won't reach the hilltop. |
| 3 | Uplistsikhe, Georgia (Country): Is One Hour Enough? | Uplistsikhe how long | How long do you need? · Is it open on Mondays in winter? | Guides say 1.5 to 2.5 hours; our tour group took 50 minutes. Uplistsikhe's official $5.80 ticket, winter hours and when to turn back. |
| 4 | Prometheus Cave, Georgia (Country): Tickets, Boat, Time | Prometheus Cave tickets | Is the boat included? · Does it run in winter? | Entry is 40 GEL (about $15.50); the boat adds 30 GEL. Our guided walk took 41 minutes. What to ask about winter boats and Mondays. |
| 5 | Batumi in Winter: Is Georgia's Black Sea City Worth It? | is Batumi worth visiting in winter | Is the beach sand or pebbles? · How does the fish market work? | Pebbles, not sand; about 96 inches of rain a year; a fish lunch that took 41 minutes to arrive. Who should go to Batumi in winter. |
| 6 | Katskhi Pillar, Georgia (Country): Can You Climb It? | Katskhi Pillar can you climb | Can visitors climb it? · How do you get there from Kutaisi? | No visitor may climb Katskhi Pillar. What you can see from below in 25 minutes, how to get there from Kutaisi, and what fog does to it. |
| 7 | Georgia (Country) Winter Itinerary: 6 Days by Road | Georgia country itinerary winter | Do Americans need a visa? · What insurance does Georgia require? | Six winter days by road: our leg times with stops, the 30,000 GEL insurance every visitor needs, US entry rules and current train fares. |
| 8 | Is the Istanbul Museum Pass Worth It? Prices and Math | is the Istanbul Museum Pass worth it | Does it cover Topkapi and the Harem? · How many sights make it pay? | The €105 pass covers Topkapi and its Harem, not Hagia Sophia, the cistern or Dolmabahçe. When it pays, and the price from April 2027. |
| 9 | Cappadocia in Winter: Will the Balloons Fly? | Cappadocia winter balloon cancelled | How often are winter flights cancelled? · Is Göreme open after the rockfall? | Balloons flew on 9 days in January 2026 and 8 in February. How to plan around that, plus Göreme prices and status after the rockfall. |
| 10 | Pamukkale in Winter: Are the Pools Dry? | Pamukkale in winter | Can you still swim there? · How long do you need? | Only a few pools held water on our winter visit. Where you can wade or swim, how long it takes, and the ticket: €30, then €35 in April 2027. |
| 11 | Are the Ephesus Terrace Houses Worth the Extra Ticket? | Ephesus Terrace Houses worth it | How long do you need at Ephesus? · When do the houses close? | The Terrace Houses add €15 to the €40 Ephesus ticket and close an hour earlier. We needed under 20 minutes. Who should pay, who should skip. |
| 12 | Antalya in Winter: Is One Evening Enough? | Antalya in winter | Is the Antalya Museum open? · What should a harbor boat cost? | Antalya's archaeology museum is gone for now. What one winter evening covers: a 42-minute harbor boat, the old town and Hadrian's Gate. |
| 13 | Turkey 6-Day Winter Itinerary: Real Bus Times and Rules | Turkey 6 day itinerary | Is six days too rushed? · Do Americans need a visa? | Six winter days, five stops, one flight: the bus legs we timed, the 308-mile one we didn't, entry rules for Americans and shopping stops. |

## Containing topic dilution
Cheapest first: pace, label, product links from two posts. Keep travel out of the menu and "More guides". Request indexing only for 7 and 13. Do not noindex: the site lacks first-hand work like this.

## Post format: ten parts to six, 700 to 1,000 words
1. **Answer,** 40 to 60 words: verdict, our time, price, who should skip it.
2. **Table:** prices, hours, closed day, with source and check date in each row.
3. **What is closed or changed,** up from sixth: it can cancel a trip.
4. **Our time:** one bar, 4 to 6 photos, the pace line, what we did not do.
5. **Getting there** from the previous stop. US flights, visas and money go only in 7 and 13.
6. **Mistakes to avoid.**

Cut the four questions and FAQPage markup (the H2s ask them).

## Keep
The timing idea; every "we did not do this" line; no Amazon links; dollars beside local money; Georgia first.
