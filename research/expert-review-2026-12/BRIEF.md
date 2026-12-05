# Shared brief for the 2026-12-05 expert review

Site: Verdict Picks, https://acts39.blogspot.com (Blogger; US-audience Amazon affiliate review blog, ~48 posts since Sept 2026, ~350 views/week).
YouTube: Prof H Lab (@profhlab, UC_U8SBTCVsVrJc-yyBuv4-Q) carries "Verdict Picks Toon" comic Shorts and season long-forms.
Repo: /home/user/claudefold, branch claude/sharp-lovelace-n7vhzq (the daily routine follows daily/README.md).

What was applied today (see `git log --since=2026-12-05 --stat` for exact diffs):
1. Model-number titles on 8 comparison posts (scripts/publish_blogger.py POSTS titles + aliases; daily/queue.json), URLs unchanged.
2. "3-second verdict" box above Key takeaways on those 8 posts (scripts/verdict_box.py, data brand/verdict-boxes.json).
3. Google favorites deeplink at the end of every post at publish time (publish_blogger.favorites_line), Follow page section; About page Organization+Person JSON-LD.
4. Answer-first, verdict-box, title, digest rules added to daily/README.md (section 4).
5. 20 new queue topics from research/amazon-us-best-sellers-2026-12.md, merged into a seasonal calendar in daily/queue.json.
6. YouTube: channel description rewritten (Prof H Lab = data-check studio behind Verdict Picks), Season 2 long-form (LIigQEAgJ8s, private, publishes 2026-12-06 15:00 UTC) metadata rewritten (shorts/season2-youtube.json), comment script scripts/youtube_comment.py, Shorts outro CTA (scripts/toon_shorts.py end card), scheduler scripts/youtube_schedule.py (2 private scheduled uploads/day), Shorts captions limited to 6 languages (scripts/youtube_localize.py SHORT_CAPTIONS, research/youtube-caption-languages-2026-12.md).
7. Reddit drafts for the owner (daily/reddit-drafts-2026-12.md); weekly email digest builder (scripts/build_digest.py, sample daily/digest/2026-12-05.*).
Research behind it: research/search-ai-visibility-2026-12.md, research/readership-growth-2026-12.md, research/amazon-us-best-sellers-2026-12.md, research/seo-ai-search-2026-09.md, research/strategy-2026-10-traffic.md.

Hard rules you must respect and also check others against: no Amazon prices, star ratings or review counts anywhere (Associates policy); never scrape amazon.com; every number attributed and dated; no invented tests ("tested" claims are false: we compare published tests); FTC/Associates disclosure near links; no secrets or personal emails in the repo; comics are AI art with disclosure.

How to work: read the files and the live pages (curl is fine; Playwright is installed: require('playwright')). Do NOT edit any file except your own report, do NOT publish, post, comment, or call the YouTube/Blogger APIs, do NOT commit. Verify before you claim: quote the file:line or URL for each finding. Rank findings: BLOCKER (wrong fact, policy breach, broken page), MAJOR, MINOR. For each give the concrete fix (exact text/code). End with "what is good and should stay". Write your report to research/expert-review-2026-12/<NN>-<slug>.md. Final reply: under 250 words, your top findings with severity.
