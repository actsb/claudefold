# Index test: five shorter posts vs five left as they were (December 19, 2026 to January 16, 2027)

Owner decision of December 19, 2026, proposal 2 of `research/index-diagnosis-2026-12-17.md`.

## Question
Fifteen posts sit at "Crawled - currently not indexed". Does a much shorter page, with the answer and the comparison table first, get any of them indexed sooner than the same kind of post left alone?

## The ten posts (frozen until January 16, 2027: no improve-day edits, no rebuilds, no republishing)

All ten were "Crawled - currently not indexed" in the lookup of December 19, 2026 (`daily/metrics/index-status-2026-12-19.json`).

| Group | Publisher key | URL | Last crawl before the test |
|---|---|---|---|
| Test | smart-tv-privacy | /2026/11/tvs-with-fewest-ai-features-2026.html | 2026-11-02 |
| Test | doorbell-no-subscription | /2026/11/video-doorbells-without-subscription.html | 2026-11-11 |
| Test | heating-cost-per-night | /2026/11/heated-mattress-pad-vs-electric-blanket.html | 2026-11-09 |
| Test | humidifier-distilled-water-cost | /2026/12/humidifier-distilled-water-cost-2026.html | 2026-12-14 |
| Test | kitchenaid-mixers | /2026/11/kitchenaid-classic-vs-artisan-vs-mini.html | 2026-12-14 |
| Control | ninja-creami-models | /2026/11/ninja-creami-vs-deluxe-vs-swirl-2026.html | 2026-12-14 |
| Control | sad-lamps-10000-lux | /2026/12/10000-lux-sad-lamps-2026.html | 2026-12-14 |
| Control | spot-cleaner-vs | /2026/12/little-green-vs-cleanslate-vs-spotclean.html | 2026-12-14 |
| Control | power-bank-recalls-flying | /2026/12/power-bank-recalls-and-airline-rules.html | 2026-12-14 |
| Control | hand-warmer-recalls | /2026/11/rechargeable-hand-warmer-recalls-2026.html | 2026-12-14 |

## What changed on the five test posts (December 19, 2026)

- The written part (`src/00-easy.html`) was cut to about 2,000 visible words:
  - TV: 3,751 → 1,989
  - Doorbell: 4,577 → 1,980
  - Heated pad: 3,338 → 1,993
  - Humidifier: 4,749 → 1,982
  - KitchenAid: 5,261 → 1,987
- Whole page, counting the cards, Price Check entries and related guides: 3,834 to 5,813 words (`check_post.py`).
- Each page opens with a one-paragraph answer and the comparison table.
- Repeated sections and the expired Black Friday and Cyber Monday advice were removed. That includes the card and Price Check lines for the doorbells and the KitchenAid.
- The verdict box was removed, so none of the five has one.
- Most YouTube embeds were removed, leaving 0 or 1 per page.
- The byline and `brand/seo-configs.json` now say "Updated December 19, 2026".
- No new facts were added. Every figure comes from the old text, `cards.json` or `infographics.json`.
- The disclosure, the "[제휴 링크 포함]" Korean summary and the "did not test" line were kept.
- Republished through the API on December 19. Indexing was requested once for each URL in Search Console the same day; all five answered "Indexing requested".
- Controls: nothing changed, and no indexing request was made.

## How to read it
- The Saturday `gsc_report.py` index table shows each URL's state. The weekly report quotes the ten states.
- Read the result on January 16, 2027.
  - Test helped: at least 2 of the 5 test posts are indexed and the controls gained at most 1. In that case, shortening the other crawled-not-indexed posts is worth proposing.
  - No signal: both groups move about the same, or neither moves. That points to the site-level trust problem in the diagnosis. Length is not the lever then; external links and fewer new posts are.
- A single "Crawled" date that moves forward, with no indexing, is not a result.
