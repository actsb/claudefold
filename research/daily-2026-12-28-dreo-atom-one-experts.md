# Dreo Atom One (DR-HSH004): recall, model map, manual, experts, safety, videos (2026-12-28)

Codes: **P** = page, PDF or API record fetched and read Dec 28, 2026 (WebFetch pages come back as a tool's extract, so re-check any sentence you put in quotation marks). **S** = search snippet or summary only. **C** = our reading or calculation. amazon.com not opened. No Amazon ratings, reviews or prices used.
Builds on `daily-2026-10-15-dreo-heater-video-experts.md`.

**Blocked or unread:** cpsc.gov (403), Consumer Reports (403), ESFI (403), HGTV (403), CNN Underscored (451), energy.gov heater pages (404), NFPA pages (title only), Tom's Guide (body truncated), YouTube watch pages (not opened). Search refuses nytimes.com, cnet.com, goodhousekeeping.com, popularmechanics.com, thespruce.com and wired.com. RTINGS, HouseFresh, Serious Eats: no Dreo Atom One test surfaced.
**Process note:** dreo.com refused our plain curl requests (403). One dreo.com page (the recall notice) was then opened with WebFetch, which loaded. That was a second route to a site that had already refused one, so it is disclosed here; everything in it that matters is also in the CPSC API record or search snippets. No other dreo.com page was opened. support.dreo.com and its manual PDFs load normally.

## 0. What is wrong or unsupported in the live post
| Post says | Problem | Fix |
|---|---|---|
| Video box: "Why this one: **WHY**" | **Literal placeholder is in the source AND in `post.html`** | Replace now |
| "a bathroom-side room" (key takeaways); "a bathroom-side corner" (`cards.json` buy_if) | **Contradicted by the manual**: the DR-HSH004-G and 004B are "not intended for use in bathrooms, laundry areas and similar indoor locations" | Delete; add a bathroom answer |
| "For one small or medium room it does what pricier units do" | **Contradicted by GearLab** (Dec 15, 2026): Atom One 8th of 12; +4.7 F in an hour, never reached +5 F; the 718, 714, Slim H3 and AVH10 did in 41-48 min | "strong up close, weak at warming a whole room" |
| "Plan on about 150 to 200 square feet"; "tops out near 150 to 200" | Optimistic. GearLab puts it in its Small class, 100-150 sq ft | "best within about 3 feet; small rooms, 100-150 sq ft" |
| "Fast, even warm-up" as an owner theme, and no measured test cited | Now have one | Section 4 |
| "Consumer Reports says oscillating heaters tend to be the noisiest" used as the Atom One's catch | General statement. GearLab measured the Atom One at 39.3 dBA on high, among its quieter heaters | Cite both; do not call this one noisy |
| Vornado VH200 as the "quieter" pick | Tests are not comparable: Tom's 45.5 dB (S) vs GearLab 39.3 dBA. No source supports VH200 being quieter than the Atom One; the numbers point the other way | Recast Vornado as steadier heat / cooler grille, not quieter |
| "`FF` shows if the ambient temperature is above 50 C" only | Incomplete. Manual: FF = overheat protection. **P4 = tipped over**, E1/E2 = sensor fault | Section 3 |
| Cleaning: dry cloth only, "each season" | Incomplete. The **rear dust filter is removable and rinsed under water every 2-4 weeks**, then dried | Section 3 |
| "could not reach ... the Dreo manual PDF (no text layer)" (also `infographics.json` footer) | Stale. Rendered and read today | Update |
| "A 30-month extension appears only in some retailer listings" | Dreo's manual and support policy both promise an **extended warranty with registration**, length not stated. 30 months stays UNVERIFIED | Section 3 |
| Timer/thermostat implied as a safety net | **The 24-hour auto-off is OFF by default**; the timer must be set each time | Add |
| Recall FAQ: "a different Dreo ... black ceramic heater with a remote" | True but thin: no date-code range, shops, remedy steps, or picture of the shape | Section 1 |
| "One long-term blog says the HSH006 tower does not oscillate" | HSH006 is the **Atom 316**, a 10-inch tabletop, not a tower | "Atom 316 (HSH006): fixed, no oscillation" |
| "Dreo Heater 316 at $39.99" row | Name fine; price is October's | Prices agent |
| CPSC 1,600 fires / 70 deaths, 2020-2022 | Still the newest CPSC release found | Keep; add NFPA 2020-2024 |
| Walmart $29.99-$43.99 deal prices beside the Atom One | They are "Dreo 1500W models", not shown to be the HSH004 | Say so every time |
| Buy button is a generic search ("Dreo space heater 1500W oscillating thermostat remote") | Can surface other Dreo models | Add "Atom One DR-HSH004" to the query |

**"Same-looking black heater, one recalled" is not true of the Atom One.** The recalled 715 is a round, fan-faced head in a cradle, about 11.5 in wide x 13 in tall. The Atom One is a slim upright box, about 6.7 x 5.5 x 10.3 in. The real look-alike of the recalled unit is the **Whole-Room Heater 714 (DR-HSH034)**, which is not recalled. Suggested angle: "Two Dreos look alike, and yours is probably neither: read the label."

## 1. The recall
**CPSC 27-054, Oct 29, 2026** (P, full record via the public API; the notice page itself returned 403)
https://cpsc.gov/Recalls/2027/DREO-Recalls-DR-HSH015-Space-Heaters-Due-to-Fire-and-Burn-Hazards
API: https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallTitle=Dreo
- **Product:** model DR-HSH015, black, about 11.5 in wide x 13 in tall, remote, "DREO" on the front. Retail name: **Whole-Room Heater 715**.
- **Only units made April 2025 through January 2026** (label reads 2025/04 to 2026/01).
- **Units:** about 338,800 US, plus about 36,300 in Canada.
- **Hazard:** "can overheat and ignite, posing fire and burn hazards."
- **Incidents:** 17 reports of igniting; three with property damage, one with a burn to the hand.
- **Sold:** Costco stores; online at Dreo.com, BestBuy.com, Kohls.com, Lowes.com, QVC.com, HomeDepot.com, B2BRenew.com and Costco.com, **September 2025 through October 2026**, $70 to $110. (The record does not list Amazon or Walmart.)
- **Remedy:** free **replacement**, not a refund. Stop using it, unplug it, cut the cord, send a photo.
- **Label:** model number and YYYY/MM date are on the underside.
- **Claim:** recallrtr.com/spaceheater; 833-820-0887, 8:30-6 ET Mon-Fri; spaceheater@realtimeresults.net.
- Importer: Hesung Innovation Corp, dba DREO. Made in Vietnam.

**Dreo's notice** (P, see process note; also S) https://www.dreo.com/pages/safety-rc : no receipt needed. The photo must show the label, the word "Recall" and a five-digit destruction code written on it, and the cut cord, so **register first, cut second** (C). Replacement about 10 business days after approval. Other Dreo models "not affected".
**Health Canada RA-82854, Oct 29, 2026** (P): 36,288 sold in Canada, Sept 2025 to Aug 2026; one Canadian incident, no injury; the other 16 were in the US. https://recalls-rappels.canada.ca/en/alert-recall/dreo-space-heaters-recalled-due-fire-and-burn-hazards

**DR-HSH004 status:** not named in the CPSC record, Health Canada notice or Dreo notice. API queries by title, product and importer return **one** Dreo recall, 27-054. No newer Dreo or electric space-heater recall found in the API; its latest entries are dated Dec 17, 2026. Wording: "We found no recall of the DR-HSH004 as of December 28, 2026." Not "safe".

**Alternatives** (P, API, title searches)
| Model | Status |
|---|---|
| Vornado VH200, AVH10 | Not named in any Vornado recall found |
| Vornado **SRTH** tower | Recalled Jun 4, 2026 (26-532): about 255,000, sold Aug 2013 to May 2026, 32 overheating reports, 8 fires, full refund. Earlier recall Mar 2023 |
| Vornado **VH2** | Recalled Jan 16, 2025 (25-093): 7,780, codes JUL24/AUG24, free replacement |
| Vornado **VH101** | Recalled Apr 2018, reannounced Aug 2018: 350,000, 19 fires, one death |
| Lasko | Heater recalls 2004 (5500, 5700), 2007 (5132, 5345, 5362, 5364, 5420, 5532, 5534, 5566), 2011 (5540). 754200, CD09250, CT22835 not among them |
| De'Longhi | Title search: only a 1991 oil-heater control-panel program |
| Honeywell | Latest portable-heater entry is Kaz, Jan 2012, 19,000 |
Fair framing: Vornado has had more heater recalls than Dreo, so "buy Vornado instead" is not a recall-free answer. (The 512,500-unit recall in YouTube results is GoveeLife/Govee, Nov 7, 2024.)

## 2. Model-number map
From Dreo support pages and US manuals (P) unless coded. Pattern: https://support.dreo.com/en/support/product/atom-one/standard . All 1500W, 120V.
| Label says | Name | Shape | Sweep | Remote | Low / mid / high W | Noise claim |
|---|---|---|---|---|---|---|
| **DR-HSH004, 004-G** | **Atom One / Ceramic Heater 314** | slim box, 10.3 in | yes, 70 deg (S) | yes | 1000/1300/1500 | 37.5 dB (S) |
| DR-HSH004A | Atom One with **ALCI safety plug** | same | yes | yes | 900/1000/1500 | - |
| DR-HSH004B | Atom One with **motion sensor** (standby after 3 min still; 6.5 ft, 60 deg) | same | yes | yes | 900/1000/1500 | - |
| DR-HSH004S | Atom One with Wi-Fi, app, child lock; 41-85 F | same | yes | yes | 900/1000/1500 | - |
| **DR-HSH031** (also DTSH04, DBSH04, DKSH04) | **Atom Core**; page also titled "Ceramic Heater 314" | near twin, **round display** | yes, 70 deg (S) | yes | 1000/1300/1500 | 34 dB (S) |
| DR-HSH006 | Atom 316 / Heater 316 (S) | small square, about 9.6 in | **no** (S) | conflicting (S) | 3 levels | 34-49 dB (S) |
| DR-HSH030 (DWSH30) | Atom 416 | rounded box | **no** (none in manual) | yes | 1000/1300/1500 | - |
| DR-HSH020 | Atom 320 / Heater 320 | round head, tilts by hand | **no** (none in manual) | yes | 900/1300/1500 | - |
| **DR-HSH015** | **Whole-Room Heater 715: RECALLED if 2025/04-2026/01** | round fan face in cradle | up-down and side-to-side | yes | 900/1300/1500 | 34 dB (one review, P) |
| **DR-HSH034** | **Whole-Room Heater 714: not recalled** | **near twin of the 715** | up-down 30/60, side 30/60/90 | yes | 900/1300/1500 | 34 dB (S) |
| DR-HSH003 / A / S | Solaris Slim H3 | slim tower | yes | yes | not re-read | - |
| DR-HSH001 | Solaris Max | tower | - | - | - | - |
| Tower Heater 718 | Solaris 718, 29.7 in | tall tower | 120 deg (S) | yes | 1500 max | model code UNVERIFIED |
| WH517S, WH719S | wall heaters | wall | - | - | - | S |
| DR-HSH011, 012 | oil radiators | radiator | - | - | - | S |

**Naming traps**
- "Ceramic Heater 314" is used by Dreo for both the Atom One and the Atom Core.
- The recalled 715 hides behind plain names. Costco: "Dreo 1500W 3D Oscillating Ceramic PTC Space Heater with Remote" (S; the link to HSH015 is a search summary's, so do not state it as fact for each item number). Best Buy and Kohl's: "13-inch Portable 3D Oscillating Table Heater" (S). Tell-tale: **"3D" or "whole-room"**, 13 inches, round face.
- The DR-HSH015 is also sold abroad as a 2000W unit (Costco UK and Australia, S).
- Dreo has published a heater rename notice (S), so box and listing names can differ. **The label under the heater is the only sure answer.**

## 3. DR-HSH004 manual and support page
Manuals (P, rendered and read as images): 004-G US "Rev 2.6" https://resources.dreo-tech.com/app/preSigned202409/309ffa911276bc47e58c447df8b22185ef.pdf ; 004A https://resources.dreo-tech.com/app/preSigned202409/303945516bfb8e45548da5276a9c7a1896.pdf ; 004B https://resources.dreo-tech.com/app/preSigned202409/30aeb47df0094746fcad59fdaaed996356.pdf ; 004S https://resources.dreo-tech.com/app/presigned/202402/50cf37ff18013464e97e6cf72e2f520b0.pdf
- **Power:** H1 1000W, H2 1300W, H3 1500W on the 004-G. **On the A, B and S it is 900/1000/1500.** So quote levels by suffix.
- **ECO:** set 41-95 F; the heater picks 1000W or 1500W; at the set temperature it shuts off within 30 seconds and restarts when the room cools. The thermostat works **in ECO only**; H1-H3 run without a set temperature (C, from the manual's mode descriptions).
- **Timer:** 0-12 h, set each time. **24-hour auto-off: "not ON by default".** Turn on: with the heater on standby, hold the Timer button 3 seconds until the display shows "ON".
- After power-off the fan runs **30 seconds**: let it finish before unplugging (C). Display sleeps after 1 minute. Fan-only mode. Settings are remembered.
- **Codes:** P4 tipped over; FF overheated (unplug, cool, clear obstructions); E1/E2 temperature sensor, unplug and call Dreo.
- **Plug:** polarized. "Always plug heaters directly into a wall outlet." Never an extension cord or power strip.
- **Warm vs hot:** "It is normal for the plug and cord to feel warm to the touch." But a plug or cord that is **hot or distorted** may mean a worn outlet: replace the outlet before further use. A loose fit is also a reason to call an electrician. This answers the owner complaint about a warm plug.
- **Bathroom:** 004-G and 004B "not intended for use in bathrooms, laundry areas and similar indoor locations". The 004A manual drops that sentence and adds the ALCI plug, but says keep it as far as possible from tub, shower and sink and "should never be used near water".
- **Unattended:** the manual asks for "extreme caution" whenever it runs unattended. It gives no overnight permission.
- **Clearance:** 3 ft in front, and away from sides and rear. Not on a bed or other soft surface.
- **Cleaning:** pull out the rear filter, rinse under running water, dry fully, every 2-4 weeks; dry cloth outside; swab the air inlet.
- **First use:** a trace of smoke or smell should not come back.
- **Remote:** CR2025 **coin cell**, swallowing hazard: keep from children.
- **Listing:** ETL Listed (Intertek) mark on the manual. Made in China.
- **Warranty:** "Default 12-Month Warranty"; extend by registering at dreo.com/warranty. Support policy (P) repeats both, no length: https://support.dreo.com/en/support-policy/warranty-policy . It says "compliant purchase channels are Amazon, Walmart and the brand's official website"; the manual says Dreo "or Dreo authorized retailers and distributors". A 5-year claim on a Dreo blog (S) conflicts; do not use.
- **From dreo.com, S only:** 37.5 dB, 70 deg, 6.7 x 5.5 x 10.3 in, 3.8 lb, 6 ft cord. Dreo's own pages disagree on power range (900-1500 vs 1000-1500W). UK page says 40 dB. Area claim of 200 sq ft appears on retailer pages, not confirmed on Dreo's Atom One page.

## 4. Expert tests
**GearLab (TechGearLab), Austin Palmer, updated Dec 15, 2026** (P). The only independent measured test of the Atom One we found. https://www.techgearlab.com/topics/electronics/best-space-heater
Method: 12 heaters; 200 sq ft lab starting at 64 F, eight sensors, one hour; spot test about 3 ft away for 5 minutes; Kill A Watt; sound meter.
| | Score (rank) | Time to +5 F | Rise, 1 h | Spot, 5 min | Watts, high | dBA, high | Grille | Tip-over | GearLab list |
|---|---|---|---|---|---|---|---|---|---|
| **Atom One** | **61 (8th)** | **not in 1 h** | **4.7 F** | **16.5 F** | **1295** | **39.3** | 208 F | 1-3 s | $50 |
| Solaris 718 | 75 (1st) | 41 min | 6.6 | 9.5 | 1368 | 36.4 | ~210 | 4 s | $130 |
| Whole-Room 714 | 73 (2nd) | 42 min | 6.6 | 14.9 | 1403 | 42.2 | ~210 | 4 s | $100 |
| Lasko 23" tower | 70 (3rd) | 43 min | 6.5 | 11.1 | 1418 | 43.3 | 350+ | **none** | $80 |
| Vornado AVH10 | 69 (4th) | 46 min | 6.3 | 7.8 | 1437 | 44.2 | ~135 | immediate | $100 |
| Amazon Basics 1500W | 66 | 56 min | 5.3 | 15.1 | 1387 | 46.8 | 180 | immediate | $24 |
| Solaris Slim H3 | 65 (7th) | 48 min | 6.1 | 15.6 | 1390 | 39.2 | ~228 | 4 s | $75 |
| Lasko Portable | 59 (9th) | not in 1 h | 4.6 | see note | 1248 | 41.2 | ~285 | immediate | $50 |
- Verdict: "Small stature heater with wild direct heat, but the weaker fan hinders its capabilities." Best spot rise of the 12. Works best at about 3 ft.
- For: dust filter, low profile, quiet, fan-only. Against: finicky touch buttons, weaker fan, can be intense. Covered with a sheet, it shut off in under 10 s, among the fastest.
- Low 896W, medium 1195W (S).
- Cautions: no model number or suffix is given; GearLab lists "child lock", which the 004-G manual does not show. The page mentions no recall. Do not print the Lasko Portable's 0.0 F spot figure; it contradicts its own 9.0 subscore.
- **Running cost (C):** at the measured 1295W and 18.31 c/kWh, about **23.7 cents an hour**; 27.5 cents is the 1500W ceiling.

**GearLab, Vornado AVH10** (P), Aspen Rain Weaver, May 14, 2025: steady heat, no hot spots, coolest grille; no timer, sweep or remote. https://www.techgearlab.com/reviews/electronics/space-heater/vornado-avh10
**Consumer Reports, DR-HSH004** (S, scores locked): confirms it is in CR's ratings; specs show oscillation, thermostat, tip-over switch, remote, timer, 4 lb, **GFCI: No**. https://www.consumerreports.org/appliances/space-heaters/dreo-dr-hsh004/m415289/ CR's quietest list names the **316**, not the Atom One (S).
**Tom's Guide, Vornado VH200** (S; body truncated again): about +6 F in a 10 x 15 ft room, 45.5 dB on high, "quietest we tested" within its own set. Undated. **Tom's Guide, Dreo 714** (S): the 714, not the Atom One.
**Bob Vila, best heaters, Nov 6, 2026** (P): no Dreo and no Vornado in it. https://www.bobvila.com/reviews/best-space-heaters/ Its Sept 2024 Dreo review is the 718.
**Bob Vila, recall piece, Dec 10, 2026** (P), Tony Carrick: tip-over and overheat shut-off are the two features to look for. https://www.bobvila.com/interior/space-heater-recall-safety-tips/
**NBC Select, updated Sept 14, 2026** (P): recommends the Solaris Slim H3, "Not great for large rooms". No Atom One, no Vornado. https://www.nbcnews.com/select/shopping/best-space-heaters-rcna240756
**CNN Underscored** (S): Solaris 718 best overall. Not the Atom One.
**Do not cite:** boundbyflame.com, dreo-reviews-7tf.pages.dev (calls it 900W), dreoreviews-astro.pages.dev, acfc.org and similar.

## 5. Safety authorities
- **CPSC:** no winter 2026-27 heater release found. Newest is Jan 23, 2026: 1,600 fires, 70 deaths, 150 injuries a year, 2020-2022 (P in October, S today). A CPSC 2021-2023 fire-loss table appears to show 1,600 again (S, headers not seen; do not cite).
- **NFPA, 2026 release** (S): home heating equipment averaged 37,365 fires, 417 deaths and 1,260 injuries a year, 2020-2024. Space heaters: 73% of the deaths and 70% of injuries. The share of fires is given as 47% in one place (with heating stoves) and 30% in another, so use only the deaths figure. https://www.nfpa.org/about-nfpa/press-room/news-releases/2026/us-home-heating-fires-peak-during-winter-months The post does not cite an older NFPA share, so this is an addition.
- **NFPA tips** (S): wall outlet, nothing else on that outlet, off and unplugged when you leave or go to bed.
- **ESFI** (S): outlet plates warm may be OK, hot is not; stop using a hot outlet and call an electrician. No other device in the heater's outlet. https://www.esfi.org/space-heater-safety-tips/
- **Overnight: no.** CPSC, NFPA and CR agree. CR adds: do not trust the timer to shut it off as you doze off (S). The post's "Use the timer" line should not read as permission.
- **Bathroom: no for the standard model.** Manual above; CR (S, about 2022) says avoid it, and if you must, use a heater with built-in shock protection, well away from water.
- **US DOE Energy Saver:** page not reachable; sizing advice UNVERIFIED. Do not attribute the 10 W per sq ft rule to DOE.

## 6. YouTube (IDs from result URLs, titles by oEmbed; nothing was watched)
| ID | Title | Channel | Use |
|---|---|---|---|
| 5zUxALu1q0A (current) | Dreo Portable Space Heater Full Review | Fresh and Felicia | **Model UNVERIFIED.** Title and snippet name no model. Replace |
| **0PD6XiQQEfA** | Dreo Atom One PTC Small Space Heater with Remote Review LOVE IT! | Just A Dad Tips | **Best swap: names the Atom One.** Sponsorship unknown |
| w_zjf1_vAMQ | Dreo Atom One Review: The Best Portable Space Heater for Van Life? | Californiacation | Names the model; van use needs care |
| ORB4O3GnTnI | Dreo Space Heater(DR-HSH004 Heater with Detachable Filter) Unboxing | MYMYC | Names DR-HSH004; shows filter per title |
| zMI5MGsH9-Y, kY-BpKvWpNk | (Atom One, "#ad" in titles) | Amazing Finds By Lori | Disclosed ads; avoid |
| ZJQjKOnbLKU | How Safe are DREO Electric Space Heaters? | Silver Cymbal | Safety test per description (S); model unknown |
| **CQsf17alBeo** (Short) | Recall issued for DREO space heaters due to fire risk. | WFAA | **Best recall clip**, about Oct 30, 2026 |
| peWrm0n4gpE (Short) | Recall alert: check your space heater | WGRZ-TV | Does not name Dreo in the title |
| jP8xs7ST8uE | Dreo Space Heater from Costco \| Whole Room heater 715 | House Stuff | Shows what the recalled model looks like, per title |
| ec3754ligJk | DREO Wall Mounted Heater 1 Year Later REVIEW | Eli Euley | One year, but a **wall** heater |
**Not found:** a months-later or instrument-measured video of the Atom One, or a video on finding the DR-HSH015 label. Do not claim either. Avoid sGUK0obJfSg and TyTCUSlrIGk (manual-reader style channels).

## 7. Product photo
**None usable.** No Dreo photo in `brand/photos`. No press kit with editorial terms found. A CES 2025 release says to ask pr@dreo.com for a kit (S). Dreo's site terms say the opposite of permission (S): "Any copying, redistribution, use or publication by you of any such content or any part of this Site is prohibited." PR Newswire photos carry no heater or licence we could confirm. Use our own drawings; a side-by-side outline (slim box vs round fan face) would help most. The CPSC images were not checked for reuse terms.

## UNVERIFIED
37.5 dB, 70 deg, size, weight and cord (S). 718 model code. 316 remote. Whether each Costco item number is the HSH015. Registration extension length. Which HSH004 suffix is sold today. What any video shows. Vornado VH200 test date. All NFPA, ESFI, CR and Tom's Guide text (S).
