# Which 11 subtitle languages for the travel videos (2026-12-16)

The owner asked for 11 languages on every travel video, chosen for the widest audience: North America, South America, Europe and Africa first.
This choice is for the 23 travel videos only. The comic Shorts keep their own six (`research/youtube-caption-languages-2026-12.md`).

## The choice

**English, Spanish, Portuguese, French, German, Italian, Russian, Turkish, Arabic, Hindi, Indonesian** (`en es pt fr de it ru tr ar hi id`).

| Region | Read by |
|---|---|
| North America | English; Spanish (Mexico, and 44.9 million people at home in the US); French (Canada) |
| South America | Spanish, Portuguese |
| Europe | German, French, Italian, Spanish, Portuguese, Russian, Turkish, English |
| Africa | Arabic (north), French (west, center and Maghreb), English (Nigeria, South Africa, Kenya, Ghana), Portuguese (Angola, Mozambique; no YouTube figure) |
| Asia | Hindi, Indonesian: the first and third largest YouTube countries; Arabic in the Gulf |

Against the list the channel used so far: Russian, Turkish, Arabic and Italian come in; Japanese, Korean, Chinese and Vietnamese go out as subtitles.
Their translated titles and descriptions stay, because YouTube search reads those.

## The numbers behind it

YouTube reach is DataReportal's ad reach for late 2025, in millions, for the listed countries only. English is the EF EPI 2026 score of the main country (lower = fewer people follow the English narration).
Trips are visits to Georgia and Türkiye together in 2025, in thousands, added up by the main language of the visitor's country (Russian = Russia, Belarus, Kazakhstan, Kyrgyzstan; Turkish includes Northern Cyprus). "Our views" are Prof H Lab's own, September 1 to December 15, 2026 (YouTube Analytics); YouTube names a country for only about 457 of the 2,380 views, so a dash means "not reported", not zero.

| Language | YouTube reach | English score | Trips to GE + TR | Our views | Decision |
|---|---|---|---|---|---|
| English | US 254, UK 56, Canada 33, Nigeria 31, South Africa 27, Kenya 12 | native or high | 6,723 | US 151, PH 34 | in: the narration |
| Spanish | 236 (MX, CO, AR, PE, CL, EC, ES) | 431 Mexico | 942 | - | in: two continents, weak English |
| Portuguese | 158 (BR, PT) | 469 Brazil | 248 | 29 | in: the largest country of South America |
| Arabic | 156 (Africa 104: EG, DZ, MA, TN; Gulf and Iraq 52) | 452 Egypt | 4,595 (about 1,160 from North Africa) | - | in: largest non-English audience in Africa, 4th in trips |
| Hindi | 500 in India, of whom about 57% speak Hindi (2011 census): roughly 285 | 479 | 393 | - | in: the largest single language after English by this count |
| Indonesian | 151 | 469 | 207 | 97 | in: low English, and the second country in our few reported views |
| Russian | 66 a month in Russia in January 2026, before the block of February 10; about 22 a day since | 516 | 10,089 | UZ 50, KZ 39 | in: first in trips to both countries; two countries in our reported views |
| Turkish | 58 | 484 | 1,542 | - | in: weak English, second in visits to Georgia |
| German | 65 | 611 | 7,392 | - | in: second in trips, although most follow English |
| French | 52 France, plus Canada, Senegal 5, Maghreb | 530 | 1,134 | - | in: France and Canada, and the language of west and central Africa, where YouTube reach is mostly not published |
| Italian | 41 | 541 | 839 | - | in: the largest European audience left; Polish is the first reserve |
| Japanese | 79 | 450 | 161 | - | out: few trips, no views, Asia already has two |
| Vietnamese | 62 | 489 | 14 | 38 | out: almost no trips |
| Korean | 43 | - | 226 | 19 | out: few trips, Asia already has two |
| Polish | 27 | 587 | 1,995 | - | out: first reserve; more trips than Italian, but two thirds of its reach and better English |
| Ukrainian | 23 | 524 | 1,163 | - | out: second reserve |
| Persian | no figure published | 462 | 3,170 | - | out: many trips, but the audience on YouTube cannot be measured |
| Bulgarian, Dutch, Romanian | Netherlands 15; the others not checked | 609 NL | 2,808 / 1,276 / 1,184 | - | out: reach |
| Swahili | Kenya 12; Tanzania has no figure | 582 Kenya | not found | - | out: Kenya follows English, the rest cannot be measured |

A viewer whose language is missing can still turn on YouTube's automatic translation of the English track.

**Weakest choices.** Hindi and Indonesian do not belong to the four regions named by the owner. They are in because the request also says "the most readers", and no unused language of the Americas, Europe or Africa comes near their reach.

**Limits.** Ad reach is not people who watch travel videos. Nationality is not language. Our own views are few (2,380) and come from comic Shorts, not travel.
YouTube does not publish how much captions add to discovery; its help pages say viewers of other languages can find videos with subtitles and that search uses translated titles and descriptions.
Check the views by country and the subtitle use again at the end of January 2027.

## How the subtitles are made

1. The burned-in English captions are short word groups. They are merged into whole sentences first (`scripts/travel_subs.py --merge`), so that other word orders work.
2. Gemini translates per language with the place, the cards on the screen, the local number format and the form of address fixed in the script.
3. `--check` compares cues, times, length and reading speed; reviewers read every language (review 10).
4. `--upload N` adds the tracks; `--status` asks YouTube what every video really has.

## Quota

One track costs 400 units, replacing one 450, asking YouTube what a video has 50. 23 videos x 11 = 253 tracks; 11 English tracks were up on December 16, so 242 remain: 96,800 units. Those 11 still hold the short word groups and are replaced by whole sentences (about 5,000 units).
The daily limit is 10,000 and resets at 17:00 Korea time (midnight Pacific). The routine runs at 18:53 and needs about 2,500 units for a Short and up to 7,000 on a day with a Short and a season long-form.
So the subtitles go up **after the routine, at night, with what is left** (at most 17 tracks a day, stopping at the quota error), in the order in which the videos go public. At 12 a day that is about 22 days, and every video is complete before its own date.

## Sources (read 2026-12-16)

- YouTube reach: `https://datareportal.com/reports/digital-2026-<country>` (late 2025); top ten of October 2026: https://datareportal.com/essential-youtube-stats
- Russia: https://ru.themoscowtimes.com/2026/02/10/roskomnadzor-pereshel-kpolnoi-blokirovke-youtube-posle-polutora-let-zamedleniya-a186865 , https://ru.themoscowtimes.com/2026/07/08/rossiiskie-videoservisi-nesmogli-vitesnityoutube-posle-dvuh-let-blokirovok-a200272
- Languages at home in the US: https://data.census.gov/table/ACSDT1Y2025.B16001
- French in Africa: https://www.francophonie.org/sites/default/files/2026-04/Synthese_rapport_Langue_francaise_dans_le_monde_2026.pdf ; Swahili: https://africarenewal.un.org/en/magazine/swahili-gaining-popularity-globally
- English scores: https://www.ef.com/wwen/epi/
- Georgia: https://api.gnta.ge/storage/files/doc/statistical-data-overview-2025.pdf , https://geostat.ge/media/83755/0505EN0204_Visits-by-country-of-citizenship.xlsx
- Türkiye: https://yigm.ktb.gov.tr/Eklenti/145395,2025yilliksinirbultenixlsx.xlsx?0 , https://yigm.ktb.gov.tr/Eklenti/155462,ekim-2026-haber-bulteni-171126xls.XLS?0
- YouTube Help on subtitles and search: https://support.google.com/youtube/answer/4792576 , https://support.google.com/youtube/answer/13338784
