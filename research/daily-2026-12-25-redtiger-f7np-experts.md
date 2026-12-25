# REDTIGER F7NP: manual, specs, experts, videos (2026-12-25)

Seen codes: **P** = page or PDF fetched and read Dec 25, 2026. **S** = search summary only. **C** = our calculation. Not reached: Wirecutter (blocked), DashCamTalk pages (bot check), the REDTIGER help-center articles (script-only page), leginfo.legislature.ca.gov (403). amazon.com was not opened. Builds on `daily-2026-10-07-redtiger-experts.md`.

## 0. What is wrong or stale in the live post (Nov 19 version)
| Post says | Now | Source |
|---|---|---|
| $93.49 no card / $109.99 with 128GB; "buy now" | **$129.99 no card / $149.99 with 128GB** ("Christmas Sale"; crossed out $149.99 / $169.98), hardwire kit listed as free with both. By the post's own price lines this is not a good price | Product page + its .json, P |
| "True 4K unconfirmed", from a forum thread | **The brand itself calls it upscaled** in two places, but also claims native elsewhere (section 1) | P |
| Hardwire kit is a separate $22-$36 buy; 3-year parking cost $177-$206 | REDTIGER's store lists "Free Parking Mode Hardwire Kit"; CR's spec list says "Hardwiring kit: Yes". Other sellers' boxes may differ (the manual's package list shows no kit). Redo the cost table | P |
| CR night scores are behind the paywall, unconfirmed | Quartz, Oct 1, 2026: front night video and both rear views "landed mid-pack in CR's testing" | P |
| CR score of 72 "as reported by BGR and SlashGear" | Neither fetched article contains the number 72. See section 3 for where 72 does appear. Fix the attribution | P |
| Make Tech Easier: date not visible, no disclosure | June 17, 2024, by David Morelo, and **sponsored by Redtiger**. Disclose or drop | P (via WebFetch summary) |
| Six extra warranty months come with official-store orders | The warranty policy and the manual require **registering** for them | P |
| "Parking mode turns off after two days without the engine" | Not found on today's product page or in the manual. Remove or re-source | P |
| "We could not open the manual" | Manual V2.6 read | P |
| Video channels not confirmed | Both confirmed (section 4) | P |
| CR insurance advice is circa 2017 | CR, Sept 14, 2026: a dash cam "may not get you a discount on your auto insurance" | P |
| "We did not verify any state code" | California and Arizona text read (section 3) | P |
| Black Friday / Cyber Monday timing | Past; rewrite | - |

## 1. Official facts
Sources:
- **[M]** F7NP User Manual V2.6, PDF created Nov 25, 2025, reseller-hosted: https://www.allcam.nl/cdn/shop/files/Redtiger-F7NP_multi_Manual.pdf (P)
- **[PP]** US product page: https://redtigercam.com/products/redtiger-f7np-dash-cam-front-rear-starvis-2-sensor-5-8ghz-wifi-20mb-s-fast-download-dash-camera-for-cars-with-gps-hdr-night-vision-170-wide-angle-24h-parking-mode (P)
- **[FAQ]** https://redtigercam.com/pages/faq (P; general to all REDTIGER cams, undated)

**4K: native or upscaled? The brand contradicts itself.**
- Upscaled: brand article dated Oct 7, 2026 (page modified Dec 16, 2026): "REDTIGER describes the 4K output as upscaled, not native." https://redtigercam.com/blogs/dash-cam/redtiger-f77-or-f7np-which-4k-dash-cam-should-you-buy (P)
- Upscaled: older, sold-out brand listing gives the sensor as "F7NP Upscaled Sensor". https://redtigercam.com/products/f7np-4k-front-and-rear-dash-cam (P, undated)
- Native: one paragraph of the same Oct 7 article says it "records natively at 4K" from an IMX678. The Australian page lists "Native 4K Clarity". https://au.redtigercam.com/products/redtiger-f7np-4k-dash-cam (P)
- Neutral: [PP] says "F7NP 4K Sensor" and "'4K' refers to exported video files with a resolution of no less than 3840 x 2160."
- Sensor part number: UNVERIFIED. The brand says only STARVIS 2; DashCamTalk lists IMX335 for the older F7N (S).
- Safe wording: "4K files, which REDTIGER's own comparison article calls upscaled, not native."

| Item | Fact | Source |
|---|---|---|
| Recording | Front 2160P 30fps, 1440P 60fps, 1080P 120fps; front 2160P + rear 1080P; front 1440P + rear 1080P | M |
| Lens | Front F1.8, rear F2.0. [PP] text says F1.5 but its spec table says F1.8 | M, PP |
| Power | Supercapacitor, not a lithium battery; input 5V/2.5A | PP, M |
| Operating temperature | -4 to 158 F (CR lists the same) | M, CR model page |
| Card size | 32GB-256GB. CR also lists 256 max. The AU page, a comparison block on [PP] and the F77 article say 512GB, so advise 256GB max | M, PP, CR |
| Loop length | 1, 3 or 5 minutes. Make Tech Easier says 1 minute is the default | M |
| G-sensor | Off/Low/Medium/High. Default not stated | M |
| Manual lock | Short press Up while recording. In playback, long press M to delete/lock/unlock | M |
| Format | Monthly, in camera; formatting deletes ALL data. A Format Reminder setting exists | M |
| Wi-Fi | Long press Up toggles it; menu OFF/2.4GHz/5.8GHz; range about 15 ft; turn off mobile data and VPN if it will not connect. Default state not stated. Local only, no remote view | M, PP |
| Time | GPS sets the clock; Time Zone and a DST ON/OFF switch are in the menu, so check the hour after each clock change | M |
| Rear camera | Mounts inside on the rear glass | M |
| Warranty | 18 months + 6 with registration; a paid 1-year extension; up to 36 months | M; https://redtigercam.com/pages/warranty-policy (P) |

**Locked files**
- [PP]: when full, "the oldest unlocked files are overwritten automatically."
- [FAQ]: event files are "generally protected", but "too many protected files can still consume storage".
- Brand article, July 21, 2026: locked clips go to a separate folder and "stay on the card until you manually delete them"; a full protected folder can **stop loop recording**; "Medium sensitivity works well for most." https://redtigercam.com/blogs/dash-cam/dash-cam-with-loop-recording (P; all models, not F7NP-specific)
- The F7NP manual does not say when, or if, locked files are ever overwritten. Do not promise "never".

**Parking mode**
- Two modes, time-lapse and G-sensor; hardwire kit needed [PP]. CR lists vibration sensing yes, motion sensing no, no pre-roll, 60 (units not shown; presumably seconds) post-roll.
- Voltage: a REDTIGER kit listing cuts power after 60 seconds below 11.8V (+/-0.2), but that listing is for T27/F4/F8/F9/F17/F77/A4/A6. https://redtigercam.com/products/redtiger-t27-f4-f8-f9-f17-f77-a4-a6-dash-cam-hardwire-kit-for-parking-monitor (P)
- The brand's Sept 1, 2026 guide says of an F7N kit's 11.8V figure that it "should not be assumed for every REDTIGER kit". https://redtigercam.com/blogs/news/parking-mode-guide (P)
- So: 11.8V is the figure for some kits; the cutoff of the kit bundled with the F7NP is UNVERIFIED.

**Model names**
- F7NP: front 4K-output + rear 1080P, GPS mount, no touch or voice. Store SKU now F7NP-V7.
- F7NP Basic: REDTIGER's bundle name, not a lesser camera. Contents have varied: 32GB + kit (old US listing), 128GB + kit (AU listing) (P).
- F7NS: front-only per its listing URL ("4k-front-car-dash-camera").
- F7N: manual (V1.0, Mar 2024) lists 2160P+1080P and a 1-year warranty. https://cdn.shopify.com/s/files/1/0635/5822/2059/files/Redtiger-F7N-User_Manual-V1.0-20240322.pdf (P)
- F7NA: IMX678 8MP front, 3.69-inch touch, voice. F7N Touch (F7NT): touch screen. Both from the brand table (P).
- F7N Pro: a separate model in the help-center list; differences UNVERIFIED.
- F7NP-EX: Best Buy listing, 155-degree rear vs 140 for the F7NP; rear resolution unclear (S).
- DashCamTalk poster: "3 different RedTiger models with F7NP 'model name'" (S).

## 2. Hours before the loop overwrites
Formula: hours = GB x 8,000 / (total Mbps x 3,600). Rule of thumb: GB x 2.22 / Mbps.

REDTIGER figures (July 21, 2026 loop article, dual-channel 4K+1080P, all models): 64GB = 3-4 h; 128GB = 6-8 h; 256GB = "12+ hours". 6-8 h on 128GB implies about 36-47 Mbps (C). **No F7NP-specific bitrate was found.**

| Card | Hours, front + rear | Days at 1 h/day | Basis |
|---|---|---|---|
| 32GB | about 1.5-2 | 1-2 | C, scaled from 64GB |
| 64GB | 3-4 | 3-4 | brand |
| 128GB | 6-8 | 6-8 | brand |
| 256GB | about 12-16 | 12-16 | brand "12+", upper end C |

- Label it "REDTIGER's estimate for its dual 4K+1080P cams, not a measurement". Locked and parking clips reduce it.
- Cross-check: DashCamTalk's F7N listing (15 + 10 = 25 Mbps, S) would give 2.8 / 5.7 / 11.4 / 22.8 h (C). Older model, so use the shorter brand figures for safety.
- Reader's own check: add the sizes of one front and one rear 1-minute clip in MB; hours = card GB x 1,000 / that total / 60.

## 3. Experts, claims and law
**Consumer Reports**
- "6 Best Dash Cams of 2026", Daniel Wroclawski, updated Sept 14, 2026. Names Redtiger among brands tested; picks and scores not visible to us. https://www.consumerreports.org/cars/dash-cams/best-dash-cams-a8390744403/ (P)
- F7NP Basic model page, modified Dec 3, 2026: specs visible, score locked. https://www.consumerreports.org/cars/dash-cams/redtiger-f7np-basic/m416465/ (P)
- Rank: BGR, Gaurav Shukla, Jan 26, 2026, "CR's top pick" (P). Jalopnik, Shane Schmid, Mar 31, 2026, top model in CR's tests (P). SlashGear, Azzief Khaliq, Apr 12, 2026, "highest-rated camera on CR's best-of-2026 list" (P).
  - https://bgr.com/2080470/dash-cams-worth-your-money-consumer-reports/
  - https://jalopnik.com/2131852/best-dash-cams-consumer-reports/
  - https://www.slashgear.com/2144114/best-dashcam-you-can-buy-consumer-reports
- Quartz, Colleen Cabili, Oct 1, 2026: strong front day video and audio; night front and both rear views mid-pack; "a stronger pick for daytime coverage than for low-light recording". https://qz.com/best-dash-cams-consumer-reports (P)
- Score 72: shown as "72/100" on REDTIGER's sold-out listing (P) and in a search summary (S). Not visible on CR.

**Other testers**
- Car and Driver, updated July 31, 2026: Viofo A329S overall, Vantrue E1 Pro S value, Miofive S1 budget. No REDTIGER in the fetched text. https://www.caranddriver.com/car-accessories/g46063800/best-dash-cams-tested/ (P)
- TechRadar, James Capell, updated Dec 10, 2026: lists the REDTIGER **F77** (sharp 4K, "fiddly file upload process"), not the F7NP; budget pick Garmin Dash Cam Mini 3. https://www.techradar.com/vehicle-tech/dash-cams/the-best-dash-cams (P)
- PCMag, John R. Delaney, June 21, 2026: REDTIGER appears only in a deals box (F7N Touch). https://www.pcmag.com/picks/the-best-dash-cams (P)
- Tom's Guide, updated Nov 16, 2026: no REDTIGER in the fetched text. https://www.tomsguide.com/best-picks/best-dash-cams (P)
- Wirecutter: Viofo A229 Pro is the pick per Viofo's blog; a "July 2026 update" is third-hand (S). Current page UNVERIFIED.
- Popular Mechanics: old URL 404; nothing found.

**Saving footage**
- Amica (insurer, undated): "Save the footage as soon as possible so it isn't overwritten. Then ask your insurer how to submit it with your claim and keep a copy for your records." https://www.amica.com/resources/auto/advantages-of-dash-cams (P)
- No IIHS, NHTSA, AAA or police page on this was found.

**Mounting law**
- California Vehicle Code 26708(b)(13), text updated Jan 1, 2026: a video event recorder may go in a 7-inch square in the lower passenger-side corner, a 5-inch square in the lower driver-side corner outside the airbag zone, or a 5-inch square at top center. It also requires a posted notice that passengers' conversations may be recorded. https://california.public.law/codes/vehicle_code_section_26708 (P, unofficial copy).
- Caveat: the statute defines the term as a device that saves only when triggered and stores no more than 30 seconds either side. A continuously saving loop cam may not fit; Vortex Radar (Nov 2026) calls it a "Gray Area". https://www.vortexradar.com/2026/11/dash-cam-laws-by-state/ (P, partly read)
- Arizona A.R.S. 28-959.01: "safety monitoring equipment" is allowed immediately behind, slightly above or slightly below the rearview mirror; nothing may obstruct the driver's clear view. Official: https://www.azleg.gov/ars/28/00959-01.htm (P). Whether a dash cam counts as that equipment is our reading, not stated.

## 4. Videos (title and channel from YouTube oEmbed, Dec 25, 2026)
Both current embeds are live:
| ID | Title | Channel | Date |
|---|---|---|---|
| zIEPnJMKCjQ | REDTIGER F7NP Dual Dash Cam Review & Driving Video | AutoFun (@AlexAutoFun) | UNVERIFIED |
| U87Wx7mMu38 | REDTIGER F7NP Dash Cam Unboxing, Setup & Review! | Matt's World DIY (@mattsworlddiy) | Mar 28, 2025 (watch page) |

Alternatives, not watched:
| ID | Title | Channel | Date |
|---|---|---|---|
| -YceV7nQd_k | Black Friday Deal: REDTIGER F7NP Dash Cam Review \| 4K Front, 1080P Rear & STARVIS 2! | Legendary Tech | Nov 23, 2026 |
| VYRhY-nAA1Q | Redtiger F7NP \| Dash Cam Footage Day & Night \| Dash Cam Review \| Best 4 K Dash Cam | Dirk On Tech | UNVERIFIED |
| G7UQ4CAaS4k | Redtiger F7NP 4K Dash Cam Review \| Best Budget Dual Dash Cam in 2025? | Modern Gadget Guy | Aug 2, 2025 |
| yKUo1AAOoeE | Redtiger F7NP Dash Cam Review - Is It Worth It? | Acavedo Nicolas | Apr 2, 2025 |
| LJ1iPkFTu-U | Redtiger F7NP Dash Cam Review, Setup & Installation Guide: Is This Dash Cam Worth Buying? | Origyn | UNVERIFIED |
| kgtvX5tL0Pg | Best Budget 4K Dash Cam? REDTIGER F7NP Real Review | Darius Buildz | UNVERIFIED |

oEmbed returned an error for BXkWMfGb-9c and dNihydrepQY (both in the October brief): do not use. 7a-NOPQ9nqY (Auto User Guide) and iAv6RSYRLvw (manuals_plus) are third-party manual readers, not REDTIGER.

## 5. Press kit
None found in the site's page list. The creator page gives only a media contact (PR@redtiger.site): https://redtigercam.com/pages/program-content-creator (P). The terms forbid reuse: "You agree not to reproduce, duplicate, copy, sell, resell or exploit any portion of the Service... without express written permission by us." https://redtigercam.com/pages/terms-conditions (P). Do not use their photos without written permission.
