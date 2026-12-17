# Verdict Picks + Prof H Lab: project guide for any Claude session

This repository holds everything for:

- **Verdict Picks**: https://acts39.blogspot.com, a US-audience Blogger site and Amazon Associates blog with the tag `verdictpicks-20`.
- **Prof H Lab**: the YouTube channel @profhlab, which carries the Toon Shorts and the season long-forms.

The owner reads reports in Korean. Write code, posts and commit messages in English.

## Where things are
- `daily/README.md`: the complete procedure (rules in section 0). Read it before writing or changing any post.
- `daily/routine-prompt.md`: the prompt of the daily cloud routine, trigger `trig_0199fgHgdp4CqDTQ4s7NnF8Q`.
  - It runs at 09:53 UTC, which is 18:53 Korea.
  - It works on this same branch.
- `daily/queue.json`: upcoming topics.
- `daily/improve-log.md`, `daily/traffic-log.md`, `daily/metrics/`: history.
- `daily/owner-actions-2026-12-05.md`: owner to-dos and the completion log.
- `daily/pc-task-card-2026-12-12.md`: browser-only tasks for a session on the owner's PC.
- `daily/local-migration.md`: how this project moved to the owner's PC folder `D:\Claude_Work2\미국구글블로그`.
- `posts/<date-slug>/`: one folder per post (`src/`, `cards.json`, `post.html`, images).
- `brand/pages/`: the hubs, About, Disclosure, Price Check, Recall Check and Toon pages.
- `brand/verdict-boxes.json`: the boxes that sit at the top of posts.
- `shorts/`: the Shorts.
  - `<id>-youtube.json` files hold titles, descriptions and the 11 languages.
  - `shorts/youtube-ids.json` records the uploaded IDs and schedules.
- `scripts/`: the pipeline, all Python standard library plus Pillow, Node with Playwright and sharp, and ffmpeg.
  - Publish: `publish_blogger.py --only <key>`.
  - Schedule uploads: `youtube_schedule.py --limit 2`.
  - Post comments: `youtube_comment.py`.
  - Check posts: `check_post.py`.
  - Track numbers: `metrics_snapshot.py`.
  - Weekly Google Search comparison and index status: `gsc_report.py` (writes `daily/metrics/search-console.md`, every Saturday).
- `research/`: briefs and reports, including `research/expert-review-2026-12/` and `research/before-after-2026-12-12.md`.

## Never
- Never print, log, commit or paste a key or token. They live only in environment variables:
  - BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN
  - YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN
  - GEMINI_API_KEY (on the PC; in the cloud the proxy injects it)
  - GSC_REFRESH_TOKEN (when set)
  - The Bing key is a GitHub Actions secret.
- Never show Amazon ratings, review counts, review quotes or Amazon prices, and never use Amazon images.
- Never scrape amazon.com.
- Never claim a product was "tested".
- No manual AdSense units (owner decision; auto ads only).
- Never push to a branch other than `claude/sharp-lovelace-n7vhzq`.
  - Pull before working: `git pull --ff-only`.
  - Pull again before pushing, because the cloud routine pushes daily.
- No personal emails or real names in this public repository.
- Commit messages carry no model names.
- Propose analysis-driven changes before applying them, unless the owner says "적용해줘".

## On the owner's Windows PC
- Use `python`, not `python3`, wherever the docs say `python3`. `PYTHONUTF8=1` is set, so files read as UTF-8.
- `FFMPEG` points to the installed ffmpeg, so `scripts/bootstrap.sh` is not needed.
  - Playwright and sharp are installed in the project's `node_modules` (git-ignored).
- The PC session's main job is what the cloud cannot do. Claude in Chrome on the owner's signed-in browser covers:
  - Blogger settings and search descriptions
  - pinning YouTube comments in Studio
  - Search Console and AdSense screens
  - Amazon Associates reports
  - Naver Search Advisor
- Leave the daily post to the cloud routine unless the owner asks, so two sessions don't publish the same day.
