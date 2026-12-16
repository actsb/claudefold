# Policy, copyright and privacy review

Checked December 16, 2026. Not legal advice. I viewed the 370 photos in `.local/travel/photos` as thumbnails, not the original clips.

## BLOCKER
1. **Video clips are not blurred.** `scripts/travel_video.py:253-256` reads the owner's original clips directly; only photos are blurred. Fix: use clips with no recognizable person, or blur them first. Check finished videos for faces and children.
2. **The trip year is in the code.** `scripts/travel_video.py:27` names it, and the repository is public. Before any commit, remove the default path.
3. **Georgian modern art cannot be a main subject here.** [Article 24](https://matsne.gov.ge/en/document/view/16198) excludes images where the work is "the main object" or that are "used for profit-making purposes".
4. **No National Palaces interiors or palace series footage.** The [2026 rules](https://www.alomaliye.com/wp-content/uploads/2026/04/milli-usul-esaslar.pdf) allow only flash-free phone photos indoors (Art. 7). Art. 22 bars commercial reuse of images and "serial program" shooting at Topkapi and Dolmabahçe; its reach over visitor snapshots is unclear. Fix: exclude `istanbul_018, 019, 023`; use street or water views in S13.

## MAJOR
5. **"No Harem" may be false** (plan.md, Post format). `istanbul_023` looks like the Harem's Imperial Hall. Ask the owner before printing it.
6. **Personal data in a photo.** `batumi_110` shows a seller's ID and phone numbers on signs. Blur them or drop it. Blur plates (`istanbul_143, 148`, `batumi_088`).
7. **Template risk.** [YouTube](https://support.google.com/youtube/answer/1311392?hl=en) refuses monetization where content "feels interchangeable from video to video", and for slideshows with minimal narrative. Twenty-one Shorts from one renderer are exposed. Fix: a third of each video in moving clips, varied openings and card order, one observation only this trip gives. Best: the owner's own voice on the long-forms.
8. **Synthetic voice.** [YouTube's list](https://support.google.com/youtube/answer/14328491?hl=en) exempts a clone of your own voice but does not settle a stock AI narrator. `scripts/youtube_upload.py:62` hard-codes `containsSyntheticMedia: False`. Set `True` for travel: disclosure alone does not limit reach or earnings. Add no AI footage of real places.
9. **S11 and S21.** YouTube bars monetizing AI personas giving legal or financial advice. Report instead: "The Georgian foreign ministry says visitors need 30,000 GEL of cover. Check the embassy page before you fly."
10. **Titles that overpromise** ([spam policy](https://support.google.com/youtube/answer/2801973?hl=en)):
    - S3: "The fortress is closed. The ridge beside it is open."
    - S7: drop "boat"; not ridden.
    - S12: "The $113 Istanbul pass leaves out Topkapi and Hagia Sophia."
    - S14: "In February 2026, balloons flew 8 days." "That month" hints at our trip date.
11. **Türkiye wording.** [UK advice](https://www.gov.uk/foreign-travel-advice/turkey/safety-and-security): insulting the nation, flag, president or Atatürk is a crime, online and wherever posted. The [US advisory](https://tr.usembassy.gov/travel-advisory-turkiye-june-2026/) says criticizing the government can lead to arrest. Avoid leaders, elections, Kurdish, Armenian or Cyprus issues, Hagia Sophia's status, and blame for the Göreme collapse or the Antalya demolition.
12. **Georgia wording.** Write "South Ossetia and Abkhazia, Russian-occupied regions of Georgia; the State Department says do not travel there." Draw no internal border.

## MINOR
13. **Search.** Reusing your own Korean posts is not spam in itself. [Google](https://developers.google.com/search/docs/essentials/spam-policies) targets many pages, translation included, with "little value". Write from the dossiers, not by translating; vary the FAQs.
14. **AdSense.** No restricted topic found.
15. **Ministry sites** (Ephesus, Göreme, Pamukkale, Archaeological Museums). Commercial images can need a permit; whether blogs count is unconfirmed. Use no museum object as a thumbnail.
16. **Clock times** beside sunset (turkey-antalya.md:12-16) hint at the date. Publish durations.
17. **Drones, airports.** No drone photos found. Drop `istanbul_228` (terminal interior).

## Photo subjects
| Subject | Decision |
|---|---|
| Chronicle of Georgia, including its chapel doors (`tbilisi_033, 039`) | Exclude; show the view from the hill |
| Mother of Georgia (`tbilisi_006, 078, 080`) | Exclude; distant skyline only |
| Gabriadze tower (`tbilisi_117, 118`) | Exclude |
| Souvenirs, paintings (`tbilisi_056, 084, 085`) | Exclude; whole stalls are fine |
| Ali and Nino | Exclude, video too |
| Alphabet Tower (`batumi_038, 106`), other modern towers (`009, 031, 046, 047, 081`), astronomical clock (`089-092`) | Exclude as close subjects; wide skyline or square stays (`068, 072, 102`) |
| Modern statues and buildings (`batumi_077`, `tbilisi_024`, `mtskheta_071, 091`) | Exclude |
| Peace Bridge, Sameba (2004) | Wide city views only (`tbilisi_069, 071, 075`); skip `004, 005, 089` |
| Basilica Cistern | Columns and Medusa stay; exclude `istanbul_121` (modern hand sculpture) |
| Outdoor works in Türkiye | Allowed on streets and squares, exteriors only (Law 5846, Art. 40) |
| Göreme | Outside only. The ministry [bans cameras in the Dark Church](https://www.haber7.com/nevsehir/2707682-bin-yillik-fresklere-ozel-koruma); guides say the same of the others |
| Hagia Sophia | Wide, no flash, nobody praying |
| Svetitskhoveli | Exterior only; no official rule found; no wedding |

Wide views lower the Georgian risk but do not remove it on a page with ads.

## Exact sentences
**Posts** (owner must first confirm payment and no sponsor):
> Prof. H paid for this group package tour, and no company or tourist board sponsored this post. "We" means Prof. H and the tour group. Times come from our photo timestamps. An AI workflow drafted the text from Prof. H's notes. Faces are blurred.

The [FTC](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) needs no disclosure when you paid yourself. If anything was free, say so at the top and inside the video.

**Video descriptions:**
> Narration: a synthetic AI voice (Google Gemini) reading Prof. H's account. Photos and clips are our own, cropped and with faces blurred. Music made by our own script. Prof. H paid for this group tour; no sponsor.

**Maps:** Natural Earth needs no credit. OSRM or OpenStreetMap data, on the map and in the description:
> Map data © OpenStreetMap contributors, openstreetmap.org/copyright

## Keep
No product links, the "not done" lines, no EXIF (0 of 370 files), clip sound dropped, dated sources, photos outside git.
