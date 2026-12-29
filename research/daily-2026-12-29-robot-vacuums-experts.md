# Robot vacuums rewrite: tests, experts, videos, manuals (brief, December 29, 2026)

How to read: **READ** = I read the page text itself. **SNIPPET** = search-result text only. **OURS** = our own calculation. Everything was accessed December 29, 2026; the date given is the page's own. No Amazon ratings, reviews or prices were used, and no amazon.com page was opened. (Vacuum Wars' overall ranking itself mixes in Amazon and app ratings: quote its lab results, not its star scores.)

Vacuum Wars (VW) pages:
- Ranking: https://vacuumwars.com/vacuum-wars-best-robot-vacuums/ (updated Dec 28, 2026, READ)
- Per-model data: `https://vacuumwars.com/compare/robot-vacuums/<slug>/` (undated live database, READ)

## 1. Normalized comparison table

Sand = % of embedded sand removed from medium-pile carpet. kPa = suction VW measured at the brush head. Obstacle = VW combined score out of 24. Hair = % of flattened pet hair. All VW unless marked. VW averages drift with date (sand 75-82%, kPa 0.83-0.99, obstacle about 16-17), so quote the average given on the same page.

| Robot | Claimed Pa | kPa / CFM | Sand | Hair | Obstacle | Height in | Threshold | Mop | Camera | Dock | VW page, date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dreame X50 Ultra | 20,000 | 0.81 / 17 | 83% | 97.5% | 20 | 3.5 turret down (4.37 up) | 1.65 single, 2.36 two-step (maker); VW crossed 36 mm (1.42) | 2 spinning pads | Yes | bag, hot wash, dry, refill, detergent | /reviews/dreame-x50-ultra, Sep 1, 2026 |
| Roborock Qrevo Curv 2 Flow | 20,000 | 0.47 / 16 | 87% | 77.5% | 16 | **4.7** | **20 mm (0.79)** | roller, with carpet cover | Yes | bag, hot wash, dry, refill; no auto detergent | /roborock-qrevo-curv-2-flow-review/, Oct 16, 2026 |
| Roborock Q7 M5+ | 10,000 | 2.24 / 11 | 75% (average) | 78.5% | 0 stars | 3.9 | 20 mm (0.79) | 1 fixed damp pad | No | bag only | /roborock-q7-m5-and-m5-review/, Oct 16, 2026 |
| eufy Omni S2 | 30,000 | 1.43 / 15 | 87% | 88.5% | **24** | 3.9 | 35 mm single, 42 double (maker); VW: 32 mm once in 3 tries | roller | Yes | bag, wash, dry, refill, detergent | /eufy-s2-review/, Aug 28, 2026 |
| Narwal Flow 2 | 31,000 | 1.92 / 18 | 84% | 88% | 20 | 3.7 | 30 mm single, 40 tiered (maker); VW 38 mm on second try | track mop | Yes (2) | bag, 212°F wash, dry, refill, detergent | /narwal-flow-2-review/, Nov 3, 2026 |
| Dreame L50 Ultra | **19,500** | 0.47 / 17 | 90% | 100% | 20 | 3.8 | 1.65 single, 2.36 two-step (maker) | 2 spinning pads | Yes | bag, 167°F wash, dry, refill, detergent | compare/dreame_l50_ultra; 20/24 stated in the X11 review |
| Shark PowerDetect (vac only) | none given | 0.6 / 20 | 80% | 89% | 2.14 stars | **4.0** | 20 mm | none | No | bagless, 60 days | compare/shark_power_detect; review updated Sep 18, 2026 |
| Roborock Saros 20 | 36,000 | 0.41 in review, **0.82 in database** / 15 | 89% | 88% | 17 | 3.13 | 88 mm two-tier (maker); VW 57 mm single | 2 spinning pads | Yes | bag, hot wash, dry, refill, detergent | /roborock-saros-20-review/, Dec 7, 2026 |
| Ecovacs X11 OmniCyclone | 19,500 | **2.35 / 23** | 85% | 100% | 20 | 3.9 | 23-24 mm | roller | Yes | bagless, 167°F wash, dry, detergent | /ecovacs-deebot-x11-omnicyclone-review/, Aug 28, 2026 |
| Ecovacs X9S Pro Omni | 30,000 | not tested | not tested | not tested | not tested | 3.7 | 24 mm | roller | Yes | bag, hot wash, dry | compare/ecovacs_x9s_pro_omni (specs only) |
| (X9 Pro Omni, older) | 16,600 | 2.76 / 27 | 89% | 97.5% | 2.91 stars | 3.8 | 20 mm | roller | Yes | same | compare/ecovacs_deebot_x9_pro_omni |
| Roomba Max 705 Vac | 13,000 listed by VW | not tested | not tested | not tested | not tested | 4.1 | 16 mm | none | Yes | bag | compare/roomba_max_705_vac_autoempty_dock (specs only) |
| (Saros 10R, not sold new) | 22,000 | 0.58 / 15 | 80% | 91.5% | **24** | 3.14 | 26 mm crossed, 36 mm failed | 2 spinning pads | Yes | bag, hot wash, dry | /roborock-saros-10r-review/, Nov 21, 2026 |

"Stars" are VW's scaled obstacle rating where I found no raw score out of 24; do not convert them.

### Other labs

| Source, date, status | Result |
|---|---|
| Tom's Guide X50 Ultra Complete, Nov 2, 2026, READ, https://tomsguide.com/home/dreame-x50-ultra-complete-review | **Hard floor: hair 84%, cereal 88%, flax 82%. Carpet: hair 34%, cereal 51%, flax 24%.** "a great choice for homes with hard floors and minimal carpet" |
| Tom's Guide Curv 2 Flow, Feb 23, 2026, READ, https://www.tomsguide.com/home/smart-home/roborock-qrevo-curv-2-flow-review | 89.5 overall (cereal 96.25, litter 97.5, pet hair 75); 4.7 in tall |
| Tom's Guide eufy S2, Jun 1, 2026, READ, https://www.tomsguide.com/home/smart-home/i-tested-the-eufy-omni-s2-and-it-excels-in-just-about-everything-except-this-one-thing | 89.25 overall (89.75 / 94 / 84); eufy's cheaper C28 scored 94 |
| Tom's Guide Flow 2, Jul 15, 2026, READ, https://www.tomsguide.com/home/the-narwal-flow-2-looks-slick-but-its-performance-misses-the-mark-for-a-usd1-500-robot-vacuum | Hard floor 76, carpet 66; Cheerios 30 and 20, litter 100 and 100, hair 100 and 80 |
| Tom's Guide best list, Nov 9, 2026, READ, https://www.tomsguide.com/best-picks/the-best-robot-vacuums | Best overall Dreame X60 Max Ultra Complete; Saros 20 best for pet hair (carpet 100 / 100 / hair 70); Shark PowerDetect **UV Reveal** best for carpet. X50: "it didn't perform very well on carpet" |
| The Hook Up, 7 flagships, Apr 8, 2026, READ, https://www.thesmarthomehookup.com/2026-ultimate-robot-vacuum-and-mop-comparison/ | High-pile pickup: eufy S2 78.8%, Curv 2 Flow 67.3%, X60 65.5%, Saros 20 62.8%, Flow 2 46.5%, X12 44.8%, Mobius 60 27%. Mud: **Curv 2 Flow "by far the best job"**, Flow 2 very good, S2 left noticeable mud. Only the Curv 2 Flow kept carpet dry. Best Overall Score: Curv 2 Flow. Curv 2 Flow failed the flat side of a 30 mm threshold and was too tall for the stool |
| TechRadar X50, Jul 6, 2025, READ, https://www.techradar.com/home/robot-vacuums/dreame-x50-ultra-complete-review | "missed crumpled up paper and shorter wires on occasion"; missed fake pet poop in one test (Pet mode helped); about 90 min average runtime against 200 quoted |
| TechGearLab, Nov 25, 2026, READ, https://www.techgearlab.com/topics/smart-home/best-robot-vacuum | L50 Ultra best on its obstacle course (4.6/5), avoided fake dog poo, socks, cords; Q7 M5+ 1.5/5; X60 0.8/5 |
| Consumer Reports, vacuum-only, Aug 28, 2026, READ (open part), https://www.consumerreports.org/appliances/vacuum-cleaners/best-robotic-vacuums-of-the-year-a7149523687/ | Two picks: eufy C10 and Roomba Max 705. The 705 is quiet, "outstanding at vacuuming up pet hair", below-par owner satisfaction for the brand. C10 only "middling" on carpet |
| The Verge, Jan 13, 2026, READ, https://www.theverge.com/22997597/best-robot-vacuum-cleaner | "It's not all about suction"; top picks Matic (3,000 Pa) and Saros 10. X50: excellent carpet oatmeal pickup, avoidance good, pads catch on rug tassels |
| RTINGS X50, SNIPPET (paywalled), https://www.rtings.com/robot-vacuum/reviews/dreame/x50-ultra | Great obstacle handling, catches on tasseled rugs; satisfactory on carpet but leaves fine debris and embedded hair |
| RTINGS Curv 2 Flow, SNIPPET, modified Jun 9, 2026, https://www.rtings.com/robot-vacuum/reviews/roborock/qrevo-curv-2-flow | Strong hard floors; poor pet hair on carpet; cannot fit under low furniture |
| RTINGS Q7 M5, SNIPPET, https://www.rtings.com/robot-vacuum/reviews/roborock/q7-m5 | No camera; poor obstacle handling (cords, tassels); clears most pet hair in one pass; quiet; its best budget pick |
| RTINGS S2 vs Saros 20, SNIPPET, https://www.rtings.com/robot-vacuum/tools/compare/eufy-omni-s2-vs-roborock-saros-20/113994/127216 | S2 avoids obstacles far more reliably; Saros 20 picks up more on floors and carpet |
| RTINGS best list, SNIPPET, Nov 6, 2026, https://www.rtings.com/robot-vacuum/reviews/best/robot | Dropped the Saros 10R as top pick (not readily available); now MOVA P50 Pro Ultra |
| Wirecutter | Blocked; third-party pages say Q7 M5+ is its top pick. **UNVERIFIED, do not cite** |

### VW top 20, December 28, 2026 (READ)
1 Qrevo Edge 3 Pro, 2 Dreame X60 Max Ultra Complete, 3 Ecovacs T90 Pro Omni (best value), 4 Dreame L60 Pro Ultra, 5 Ecovacs T80S Omni, 6 Mova Mobius 60, 7 **Narwal Flow 2**, 8 Mova Z70 Ultra Roller, 9 **Saros 20**, 10 Mova V70, 11 Dreame L60 Ultra PE, 12 Roomba Max 875 Combo, 13 Saros 20 Sonic, 14 Narwal Freo 20, 15 **eufy Omni S2**, 16 Yeedi S20 Infinity, 17 Qrevo Edge 2, 18 Dreame Matrix10, 19 **Dreame L50 Ultra**, 20 eufy Omni E35. **X50 Ultra, Curv 2 Flow, Q7 M5+, X11 and Shark are not in it.**

## 2. The central point: what Pa does and does not predict

Matched pairs, one lab per row:

| Higher claim, worse result | Lower claim, better result | Lab |
|---|---|---|
| Saros 20, 36,000 Pa: 62.8% | Curv 2 Flow, 20,000 Pa: 67.3% | Hook Up, high-pile carpet |
| Mobius 60, 30,000 Pa: 27% | Curv 2 Flow, 20,000 Pa: 67.3% | Hook Up |
| Saros 20, 36,000 Pa: about 3 g less (of 40 g) | Saros 10R, 22,000 Pa | Hook Up |
| Saros 20, 36,000 Pa: 17/24 | Saros 10R, 22,000 Pa: 24/24 | VW obstacles |
| Saros 10R, 22,000 Pa: 0.58 kPa, 80% | Dreame X50, 20,000 Pa: 0.81 kPa, 83% | VW |
| Flow 2, 31,000 Pa: 84% | L50 Ultra, 19,500 Pa: 90% | VW sand |
| Ecovacs T90 Pro Omni, 30,000 Pa: 81% (database) | Qrevo S5V, 12,000 Pa: 92%; Q10 S5+, 10,000 Pa: 96% | VW sand |
| Curv 2 Flow, 20,000 Pa: 0.47 kPa | Q7 M5+, 10,000 Pa: 2.24 kPa | VW bench |

Measured suction does not settle it either: the Q7 M5+ has almost 5 times the Curv 2 Flow's measured suction and removes less sand (75% against 87%).

**OURS: correlations across the VW database** (embedded in any compare page; color variants merged; blanks and zeros dropped; not an experiment):

| Claimed Pa against | Robots | Spearman | Reading |
|---|---|---|---|
| Suction VW measured | 149 | 0.13 | no useful link |
| Airflow measured | 149 | 0.04 | none |
| Embedded sand | 150 | **0.50** | moderate link |
| Embedded sand, robots claiming 18,000 Pa or more | 63 | 0.31 | weak |
| Flattened pet hair | 129 | 0.19 | weak |
| Obstacle rating | 114 | 0.30 | weak |

Average sand removal by claim: 10,000-17,999 Pa 80% (range 66-96); 18,000-24,999 Pa 84% (57-96); 25,000 Pa and up 89% (80-96).

**So "almost nothing to do with pickup" is too strong.** Higher-claim robots do clean carpet somewhat better on average, plausibly because they are newer and have newer brushes (our inference). Defensible wording: "The Pa on the box does not tell you the suction a lab will measure, and between two current robots it is a poor guide to which cleans better."

Expert lines: Hook Up, "carpet pickup is mostly about brush design rather than suction"; VW, "higher numbers don't always translate to better cleaning" (both READ, pages above).

## 3. Our present claims, checked

| Claim | Verdict |
|---|---|
| Saros 10R 24/24 | True (VW, READ) |
| eufy S2 24/24 and 87% sand | True (VW, READ). 24/24 is VW's own page, not only eufy's blog |
| "24-object course" | **Wrong wording.** VW: "This is not a single course with 24 objects tested simultaneously", it is several rounds plus a torture test, maximum 24 |
| Saros 20 is 14th of 20 | **Out of date.** 9th on Dec 28, 2026. The Nov 19 position cannot be rechecked on the live page |
| Saros 20 0.41 kPa against 0.99 | True in the review, but VW's database says 0.82. Say both or drop it. Our 02 chart credits RobotVacHub for the Saros 20 figure; the source I found is VW |
| Saros 20 "average obstacle avoidance" | Supported: 17/24 against an average of 16 |
| X50 3.5 in turret down | True: 89 mm down, 111 mm (4.37 in) up. https://global.dreametech.com/products/x50-ultra (READ) |
| X50 "climbs 2.36 in" | **Misleading alone.** 60 mm is two steps; one step is 42 mm (1.65 in) (same page) |
| X50 obstacle result | 20/24, "significantly above average" (VW, READ) |
| X50 as the "Mostly carpet" pick at $800+ | **Weak.** Tom's Guide 24-51% on carpet; VW 83%; RTINGS leaves embedded hair. L50 Ultra has the better VW carpet numbers (90%, hair 100%) |
| TechRadar short cables | True ("shorter wires"), plus paper and fake pet poop |
| L50 3.8 in | True (VW). Claimed suction is **19,500 Pa in the US**, not 20,000 |
| Q7 M5+ camera-free | True (RTINGS snippet, VW). **Our own card says "360° LiDAR + PrecisionVision camera": wrong, and contradicts our FAQ.** PrecisionVision is iRobot's name |
| Q7 M5+ twelfth-highest suction "TechGearLab ranked" | **Wrong lab: Vacuum Wars** ("12th-highest score on record"; its summary box says 14th) |
| Curv 2 Flow "~4-inch", "AdaptiLift threshold climbing", skip if thresholds over an inch | **Wrong.** 4.7 in (Roborock US, https://us.roborock.com/products/roborock-qrevo-curv-2-flow, READ); VW: no advanced climbing, 20 mm (0.79 in) |
| Shark PowerDetect 2.7 in, recommended for low sofas | **Do not use.** VW lists 4.0 in for the vacuum; RTINGS 4.1 in for the RV2820ZE (snippet, inferred from an unlabeled pair). 2.7 is TechRadar's figure for the mop model. Shark's US page gives only the 16.9 in boxed/dock height. Measure or remove from the low-furniture rows |
| Narwal 212°F wash | True for the dock wash; the mop runs at 140°F while cleaning (https://us.narwal.com/products/narwal-flow-2-robot-vacuum-and-mop, READ). CGMagazine says 158°F (snippet) |
| Flow 2 is the best mopper | **Defensible, but labs disagree on the runner-up.** VW's Oct 2026 retest (after a firmware update) put Flow 2 stain removal "well above our studio averages" (READ). Hook Up (Apr 2026) put the Curv 2 Flow first on mud and Flow 2 second |
| Curv 2 Flow as the mopping-on-a-budget pick | **Contested.** Hook Up: best mopping of 7 flagships. VW: combined mopping score 13.7 against a 22.75 average, "among the lowest-performing" it has tested (READ, page above). Tell readers both |
| "Camera robots steer around pet accidents" | Too strong: the X50 missed fake poop in one TechRadar test |
| Qrevo S5V "camera obstacle avoidance" | **Wrong.** Roborock: "Powered by structured light" (https://us.roborock.com/products/roborock-qrevo-s5v, READ); VW camera: no |
| eufy S2 "quietest flagship" | **UNVERIFIED**; no source with decibels found |
| "Saros 10R beats 30,000 Pa rivals in pickup" | Weak: VW gives it 80% sand, below most 30,000 Pa robots. Use the pairs in section 2 |

## 4. Maintenance from the makers' manuals (all READ)

| Part | X50 Ultra | Curv 2 Flow | Q7 M5+ (Q7 Series manual) |
|---|---|---|---|
| Filter | clean every 2 weeks, replace 3-6 months | clean every 2 weeks, replace 6-12 months | clean every 2 weeks, replace 6-12 months |
| Main brush | clean every 2 weeks, replace 6-12 months | clean every 2 weeks, replace 6-12 months | clean every 2 weeks, replace 6-12 months |
| Side brush | clean every 2 weeks, replace 3-6 months | clean monthly, replace 3-6 months | clean monthly, replace 3-6 months |
| Mop | replace 1-3 months | clean as needed, replace 1-3 months | clean after each use, replace 3-6 months |
| Dust bag | 2-4 months | no interval seen (VW: 65 days) | no interval seen |
| Dirty water | empty after each use | clean as needed | no tank in dock |
| Other | washboard filter 1-2 months; sensors monthly | sensors as needed | sensors as needed |

- X50 manual: https://support.dreametech.com/hc/en-us/article_attachments/11777296704271. Table checked on the rendered page (p. 20). Dreame adds that the frequency depends on actual use.
- Curv 2 Flow manual: https://gl-files.roborock.com/product/center/images/v69683fac9d085.pdf
- Q7 Series manual: https://support.roborock.com/hc/en-us/article_attachments/46040053072537. Its cover says "Q7 Series"; it does not name the M5+ in the text I extracted.
- Drying: Roborock says let a rinsed filter dry at least 24 hours (both manuals). Q7: after mopping, empty the water tank, wash the mop cloth and air-dry it to prevent odors. Curv 2 Flow: the dock dries the roller after washing (duration adjustable; can be switched off, so check it is on); if you take the roller out, clean it and air-dry it thoroughly. X50: 113°F hot-air mop drying, wash up to 176°F (https://www.dreametech.com/products/x50-ultra, READ).
- Height and thresholds: Q7 M5+ 3.9 in tall, 2 cm (0.79 in) climb (https://us.roborock.com/products/roborock-q7-m5-plus, READ). I found no maker rule for minimum furniture clearance; advising a small margin over the robot's height is our advice.

## 5. Videos (titles and channels confirmed through YouTube oEmbed; I did not watch them)

| ID | Title | Channel | Use |
|---|---|---|---|
| XC-o6ZgIkVQ | Dreame X50 Ultra after 1 year: 50% OFF for Black Friday! | Max Tech | **Best long-term X50 update** (title is sale-dated) |
| XgD_egtHMfs | Dreame X50 Ultra after 4 Months - How This High-End Robot Vacuum Held Up | Max Tech | Neutral-title alternative |
| vWRGOpD3AlU | The Secret to a Clean Floor (It's Not Just High Suction) Robot PA Explained | Just A Dad Approved | **Suction-myth explainer** |
| 8KaztjWcqns | Roborock Curv 2 Flow After 90 Days — Should You Actually Buy It? Review | Just A Dad Approved | **Curv 2 Flow** |
| 8D_1nFEneZA | Roborock Qrevo Curv 2 Flow: High Hopes, Mixed Results | Vacuum Wars | Critical counterweight |
| vJrQ91fYapU | Roborock Q7 M5 / M5+ Review - A Budget Combo Robot Vacuum | Vacuum Wars | **Q7 M5+** |

Existing:
- eNPxHnvu28Y: OK, "Dreame X50 Ultra REVIEW - I Like This One!" (Vacuum Wars)
- LRzkqir_3JA: OK, "Eufy Omni S2 Review: Is This Eufy's Best Robot Yet?" (Vacuum Wars)
- RXKR7-McdF0: live, but titled "Roborock Saros 10R: Pros, Cons & Why It's Our #1 Pick (For Now) - REVIEW"; keep only on the 10R card
- **Uds_JMLAMIY is dead** ("This video is unavailable"). It is embedded in 00-easy.html: remove it
- TkjJHdzrYd0 and SvulXUIiQXs: live

## 6. Press photos: none saved

Already in brand/photos: X50 Ultra, Saros 10R, Saros 20, Flow 2, X11, Max 705. Missing: Curv 2 Flow, Q7 M5+, eufy S2, L50 Ultra.

| Model | Found | Why not saved |
|---|---|---|
| Curv 2 Flow | https://www.prnewswire.com/apac/news-releases/say-goodbye-to-christmas-chaos-as-roborock-announces-aussie-availability-for-two-new-industry-leading-products-302584518.html ; image https://mma.prnewswire.com/media/2796740/Qrevo_Curv_2_Flow_picture.jpg?p=original (740x492) | Room scene, product small; no permission sentence |
| eufy S2 | CES release https://www.prnewswire.com/apac/news-releases/anker-innovations-showcases-iconic-lineup-of-charging-smart-home-and-entertainment-devices-during-ces-2026-302653836.html | Its image is a keynote stage, not the product |
| L50 Ultra | Dreame sale releases, Oct 5 and Nov 18, 2026 | No product image |
| Q7 M5+ | No release found | none |

Guessed press-page addresses on the Roborock, eufy, Anker and Dreame sites returned 404. **Terms warning:** PR Newswire's terms (https://www.prnewswire.com/terms-of-use/, READ) bar republishing content submitted by another user "without the express permission of the owner". They do not grant editorial use. Our X50, 10R, Saros 20, Flow 2 and X11 photos cite PR Newswire releases, so their permission basis needs a check. Use name tiles for the four missing models.
