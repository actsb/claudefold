# Deal videos (New Year 2027)

One long-form and four Shorts for `posts/2027-01-new-year-sales-2027-best-sellers`. Real photos, text and price cards only; no drawings of products.
`photo-credits.json` lists the openly licensed room and pet photos; a product photo needs a licence that covers video.

On the owner's PC, after the post is live:

1. `python scripts/deal_video.py shorts/deals/<id>.json` for each id in `meta.json` (Gemini voice), then `--thumb shorts/deals/long-ny-buy-or-wait.json`.
2. Look at each `.sheet.jpg` in `.local/deals/video` and check the sound.
3. `python scripts/deal_upload.py --translate`, then `--upload` (private, with the publish times in `meta.json`). IDs go to `shorts/deals-ids.json`.
4. In Studio: set the long-form as the related video of each Short.

Publish times keep clear of the daily comic Short (18:00 New York) and the travel Shorts (about 14:30). Move them in `meta.json` if a time has passed.
