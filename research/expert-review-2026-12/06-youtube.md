# 06 · YouTube Shorts growth review (2026-12-05)

Reviewer role: YouTube Shorts growth strategist. Scope: the channel description (commit 9dc1e75, text in
`chdesc.py`), `shorts/season2-youtube.json`, `shorts/ep8-youtube.json` to `ep17-youtube.json`, the end-card CTA in
`scripts/toon_shorts.py`, `scripts/youtube_comment.py`, `scripts/youtube_schedule.py`, the caption-language choice and
analytics in `research/youtube-caption-languages-2026-12.md`, and the brand overlap with the old AI-tools channel.
No YouTube API calls were made. The channel's public pages (youtube.com/@profhlab/about, /shorts, /videos, /playlists)
were read with curl on 2026-12-05 ~11:38 UTC; frames were pulled from the local mp4s with ffmpeg.

## The data this review stands on

| Fact | Value | Where |
|---|---|---|
| Subscribers / videos / lifetime views | 4 / 20 / 1,909 | youtube.com/@profhlab/about, read 2026-12-05 |
| Joined | Aug 29, 2026 | same |
| Channel link in header | "Verdict Picks reviews" → acts39.blogspot.com | same (channelExternalLinkViewModel) |
| Public Toon Shorts and views | Ep2 heater 806 · Ep3 doorbell 150 · Ep7 stew 91 · Ep6 jump starter 84 · Ep1 robot vacuum 8 · Ep5 Kindle 3 | youtube.com/@profhlab/shorts, read 2026-12-05 |
| Public AI-tools Shorts still on the channel | 11 (e.g. "Which chatbot should you actually pay for?" 55 views, "The scarce skill is no longer typing code" 171) | same |
| AI long-forms and playlists still public | 2 long-forms ("Why AI Builds Generic Junk…", "The 4-Word Defense Against Voice-Clone Scams…"); playlists "What AI Really Costs", "AI Safety & Scams", "AI Jobs & Careers", "Site Tour" next to "Verdict Picks Toon" | /videos, /playlists |
| Views 2026-11-24 to 12-04 | 1,183; Shorts feed 1,077 (91%), search 53, channel page 32; mobile 1,034 | research/youtube-caption-languages-2026-12.md:48-62 |
| Avg view duration by country | 7 to 14 s (Korea 25 s) | same, table at :50-58 |
| US share of views | 69 of 1,183 (5.8%); Indonesia 97, Uzbekistan 50, Kazakhstan 39, Vietnam 38, Philippines 34 | same |
| Short lengths | 36.3 to 45.1 s (ep8-17), 53 to 60 s (ep1-3) | `seconds` in shorts/epN-youtube.json |

So the average Short is watched for roughly a quarter to a third of its length (7-14 s of 36-45 s), and one Short
(Ep2, a fire/safety hook) produced about two thirds of all Toon views. Almost all views come from the Shorts feed,
which means **the first frame, the first line and the swipe-away rate decide everything**; titles, tags and
descriptions matter much less than they do for long-form.

---

## BLOCKER

None found in my scope (no Amazon prices, star ratings or review counts in the YouTube metadata I read; disclosures
present in every description; prices in Short descriptions are Target/maker prices with dates).

---

## MAJOR

### M1. The Season 2 title says earbuds and mixers were recalled
`shorts/season2-youtube.json:28`:
`6 Buying Traps Exposed: Recalled Hand Warmers, Earbuds, Mixers & More | Verdict Picks Toon S2`
"Recalled" reads as applying to the whole list. Only the hand warmers (CPSC 26-659, 27-009, 27-011) were recalled; the
earbuds episode is about phone compatibility and the KitchenAid episode is about bowl size. This is a factual
implication about named product categories (and, via the tags, about KitchenAid and Ninja) on a video that goes public
2026-12-06 15:00 UTC. It is also 93 characters, so the end is cut off in search and suggested.
**Fix (before it publishes; Studio title edit or a metadata update):**
`6 Buying Traps: The Hand Warmer Recall, AirPods on Android, KitchenAid Mixers & More` (84 chars)
and in the description's first line replace "Don't fall for recalled winter gear, the wrong model number or a fake discount."
with "Check the hand warmer recall, the phone your earbuds need and the mixer bowl you can really use, before you buy."

### M2. The blog URL and the AI disclosure sit under the Shorts UI
`scripts/toon_shorts.py:40-41`: the band draws "Full review & today's price: acts39.blogspot.com" at y = 1800 and
"Characters are fictional · art made with Google Gemini (AI)" at y = 1848 on a 1920-px frame. On a phone the Shorts
player covers the bottom of the frame with the title, channel name, Subscribe button and music line (and the right edge
with like/comment/share). The frames I pulled (ep14 at 12 s and 38 s) show both lines in exactly that strip. The only
on-screen route to the blog, and the on-screen AI disclosure the brief requires, are effectively invisible in the feed.
Same problem at the top: "VERDICT PICKS TOON · EP 14" at y = 92 sits under the player's top bar.
**Fix (`band_svg`, from the next build):** move the bottom pair up into the safe zone and keep text off the right
~140 px:
```python
+ t(VW / 2 - 60, 1430, bottom, 38, 800, "#FFFFFF")
+ t(VW / 2 - 60, 1478, "Characters are fictional · art and voices: Google Gemini (AI)", 24, 500, "#C9D4E5")
```
and the top label at y = 210 / title at y = 270+ (shift `158 + i * 56` to `270 + i * 56`). Note the disclosure line
also adds "voices", which are AI too (`"voices": "Google Gemini TTS"` in every epN-youtube.json) but are not disclosed on
screen.

### M3. The first two seconds are a static title card and a set-up line, not a hook
`scripts/toon_shorts.py:122-125`: shot 0 is always the cover still with a 5% push-in (`still(..., zoom=0.05)`),
narrated with the title, subtitle and thumbnail lines. The frames at 0.1 s, 1.5 s and 3.0 s are practically identical
(ep2, ep5, ep8, ep15). Shorts viewers never see a thumbnail; the first frame is the thumbnail. And the opening lines
(from `shorts/epN.en.srt`) are mostly third-person set-ups:
- ep9 "Jo's buying earbuds for Grandma." · ep13 "Sam wants soft serve!" · ep15 "Jo finds white dust everywhere!"
- ep8 "Jo checks the recall before Grandma plugs in!" — this one defuses its own tension (she already checked).
- ep17 "Ten Thousand Lux, From Where?" — the title read aloud.
The one Short that worked (Ep2, 806 views) is the exception that proves the rule: a fire in the first frame and
"GRANDMA, NO!" — visible danger, a person you care about, no set-up. Ep5 ("Bath book with tongs?!", no stakes) got 3.
With 7-14 s average views on 36-45 s videos, the loss is happening in the first seconds.
**Fix, format rules (put them in `toon_voice.write_script`'s prompt at scripts/toon_voice.py:39-45 and in README
section 4):**
1. Line 1 is spoken within 0.2 s, at most 9 words, second person or a direct question, and states the trap or the
   number the viewer has right now. Never a character introduction, never the episode title.
2. Shot 0 holds for at most 1.6 s (cap `dur[0]`), with a stronger push (`zoom=0.15`) or, better, opens on the comic's
   impact panel (the "turn" panel after the 500 px gap) and then cuts to "Ten minutes earlier…".
3. Burn the spoken line in as large captions (2-4 words at a time, ~72 px, y ≈ 1150-1350). Caption tracks are off by
   default in the Shorts player; muted viewers currently get only the small balloon text.
4. Target 20-30 s (6-8 shots, `"words": 70`), not 36-45 s.
5. The last line loops into the first (the closing beat ends on the question the first line asks), so a rewatch feels
   seamless; Shorts count replays.
Suggested prompt sentence to add after "Total under {words} words.":
`Shot 0 is the hook: exactly ONE line, at most 9 words, said by the narrator to the viewer ("your", "you") or as a direct question, naming the trap or the most surprising number in the shot texts. Never introduce a character and never read the title.`

**Hook lines for the episodes still waiting** (all facts are already in each Short's "Facts in this Short"; numbers keep
their sources in the description):

| Ep | First 2 seconds: spoken line / burned-in text | First visual |
|---|---|---|
| 9 earbuds | "AirPods on an Android phone? Here's what you lose." / AIRPODS + ANDROID = ? | June holding a non-iPhone, white earbuds case open |
| 10 KitchenAid | "The smallest KitchenAid costs more than the Classic?" / SMALLER BOWL. BIGGER PRICE? | three identical mixers in a row |
| 11 Black Friday | hold (see M5) | |
| 12 smart glasses | "'Smart glasses' means three different things. Which one did you buy?" / 3 KINDS | three pairs side by side |
| 13 Ninja CREAMi | "More programs on your CREAMi? Count the pints first." / 16 oz · 24 oz · SWIRL | three pint tubs that don't fit each other |
| 14 AirTag | "An AirTag won't pair with an Android phone." / AIRTAG ✕ ANDROID | June's Android phone, tracker on keys |
| 15 humidifier | "White dust on your books? That's your tap water." / WHITE DUST = TAP WATER | the "snowy" bookshelf |
| 16 Owala | "Water tastes like a basement? Pull this ring." / PULL THE RING | the gasket coming out of the lid |
| 17 SAD lamp | "10,000 lux — from how far away? The box won't say." / 10,000 LUX… AT WHAT DISTANCE? | tiny lamp far from June's face |
| future recalls | "1.5 million of these were recalled. Flip yours over." / CHECK THE BOTTOM | hand on the model-number label |

ep9 to ep17 are already rendered. Re-rendering costs Gemini TTS calls, so the cheap path is: change the titles now (M4),
apply the hook rules from the next episode on, and re-render only ep14-ep16 if time allows (they publish Dec 9-10).

### M4. Titles: series label eats the space, products are missing, and Black Friday language is out of date
Every Short title ends "| Verdict Picks Toon Ep.N #Shorts" (e.g. `shorts/ep13-youtube.json` title
"Most Programs Wins? Count the Pints First 🍦 | Verdict Picks Toon Ep.13 #Shorts"). In the Shorts player only the first
~40-50 characters show over the video, "#Shorts" is not needed (YouTube classifies by length and aspect ratio), and
"Ep.13" tells a new viewer they are missing context. Several titles never name the product people search for
(ep12 "Which Smart Glasses Film a Beagle?", ep13 no "Ninja CREAMi", ep16 no "Owala"). Search is only 4.5% of views, but
the title is also what the system reads to decide who the video is for.
**Fix:** product name in the first 40 characters, one trap, gift intent where it is true (Dec 7-24 is gift season),
series name in the description only. Replace the English `title` in each JSON before its upload (the translation cache
in `shorts/epN-i18n-cache.json` re-translates automatically when the title changes, or set the other languages to the
English title, see M6):

| Ep | New title |
|---|---|
| 9 | `Buying AirPods for Grandma? Check Her Phone First 🎧` |
| 10 | `Smallest KitchenAid, Bigger Price? Check the Bowl 🍪` |
| 12 | `"Smart Glasses" Means 3 Different Things 🕶️ Ray-Ban Meta vs Xreal` |
| 13 | `Ninja CREAMi: Most Programs ≠ Best Pick. Count the Pints 🍦` |
| 14 | `AirTag + Android Phone? Grandma's Key Tracker Problem 🔑` |
| 15 | `Humidifier White Dust? It's Your Tap Water 💧` (current "$130 a Month for Humidifier WATER?" states the top of the post's $26-$130 range as if typical: posts/2026-12-humidifier-distilled-water-monthly-cost, "up to $130 on warm mist all day") |
| 16 | `Owala Tastes Like a Basement? Pull This Ring 💧` |
| 17 | `10,000 Lux From HOW Far? The SAD Lamp Box Trap ☀️` |

ep9, ep10 upload on the next daily run (`python3 scripts/youtube_schedule.py --plan`: ep9 publishes Dec 7 11:00 NY), so
their titles must change before that run or in Studio afterwards.

### M5. ep11 (Black Friday) and the "Cyber Monday" copy publish after the season is over
`python3 scripts/youtube_schedule.py --plan` puts ep11 "40 Deal Tabs at 6 a.m." on **Dec 8**, eleven days after
Black Friday (Nov 27, 2026). Its story is "Black Friday, 6:02 a.m." and its hashtags are `#BlackFriday #CyberMonday`.
ep12's description quotes the "Cyber Monday week" Meta.com sale (Nov 20-30) and ep9, ep10, ep13 descriptions/tags say
"Black Friday price lines", "Jo wants to buy her a KitchenAid stand mixer on Black Friday", "Cyber Monday ice cream maker".
Expired-deal language in December lowers relevance and invites "this deal is over" comments.
**Fix:** hold ep11 until the next deal event (Prime Big Deal Days / next Black Friday) by adding a hold flag to
`pending()` in `scripts/youtube_schedule.py:34`:
```python
eps = sorted((k for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict) and todo(v) and not v.get("hold")
```
and `"hold": "Black Friday story; publish before the next deal event"` on `ep11` in `shorts/youtube-ids.json`.
In ep9, ep10, ep12, ep13 replace "Black Friday"/"Cyber Monday" in the description lead and tags with "holiday gift" /
"Christmas gift" wording; leave the dated price facts as they are (they are dated).

### M6. The language setup pulls the Shorts away from the only audience that can buy
The goal of the channel is US readers for an Amazon.com affiliate blog, yet 5.8% of views are from the US.
`scripts/youtube_upload.py:59-67` sends 10 translated titles/descriptions as `localizations`, so an Indonesian or
Vietnamese viewer sees the Short with a native-language title, and the caption choice in
`research/youtube-caption-languages-2026-12.md:64` ("Final Shorts subtitles: en, id, vi, pt, es, ko") was picked from the
very country mix that this localization helps create. The research note itself says the Uzbek/Kazakh viewers "cannot buy
through Amazon.com links"; the same is true of Indonesia, Vietnam, Brazil and Korea. Non-US views are not harmful in
themselves, but they cost quota (each caption 400 units) and they teach the system that the Shorts are for those feeds.
**Fix (a two-week test, then decide):** for Shorts only, upload `en` metadata plus `es` (US Spanish speakers), and
captions `en, es`. In `scripts/youtube_localize.py` set `SHORT_CAPTIONS = ["en", "es"]`; in `youtube_upload.py` build
`localizations` only from `("es",)` when `m["orientation"] == "1080x1920"`. Keep 11 languages on long-forms. A Short
then costs about 1,600 + 800 = 2,400 units instead of ~4,100 (the repo's own figures), leaving room for playlist inserts
and comments. Re-run the same Analytics country query on 2026-12-20 and compare the US share and the US average view
duration with the Nov 24-Dec 4 baseline (69 views, 14 s).

### M7. The new end-card CTA changes nothing on the scheduled Shorts, and is left to the LLM
The commit changes the end-card *input text* in `scripts/toon_shorts.py:127`, but (a) ep8-ep17 are already built, and
their last lines are "See the full review on Verdict Picks!", "Full review on Verdict Picks!" etc. (`shorts/epN.en.srt`),
with no way to get there; (b) `toon_voice.write_script` (scripts/toon_voice.py:35-37) returns the cached
`narration-short.json` whenever it exists with the same shot count, so even a rebuild keeps the old CTA; (c) for new
episodes Gemini rewrites the CTA freely ("tightened or punched up"). Also, already-public ep1, ep2 (the 806-view one) and
ep3 end with "Full guide and sources: link in the description!" (shorts/ep2.en.srt, cue 16), which the README forbids.
And the visual end card is the blog's last comic slice: ep14 ends on "…compared below." with a green arrow pointing
down at the Shorts title strip (frame at 38 s), plus 7-pt fine print.
**Fix:** make the CTA a fixed line appended after the LLM script, not a suggestion to it, in `toon_shorts.py` after
line 128:
```python
cta = ("Flip yours over: the recall list is on Verdict Picks. Tap Prof H Lab." if "recall" in yt.get("title", "").lower()
       else "Full table on Verdict Picks. Tap Prof H Lab, then the link.")
script[-1] = [l for l in script[-1] if "Verdict Picks" not in l["text"]] + [{"who": "vera", "text": cta}]
```
and render a Short-specific end card (big text: "Full table + sources → tap **Prof H Lab** → Verdict Picks link",
no "below", no arrow) instead of the blog's last slice. For ep1-ep3: leave them (re-uploading loses their views), but
pin the comment from M8 under each.

### M8. The pinned-comment script builds nonsense search phrases, and two different pin texts exist
`scripts/youtube_comment.py:26-29` takes the queue title, or falls back to the Short's title when the post is not in
`daily/queue.json`. Dry-running `text_for` for the scheduled Shorts gives:
- ep4: `search Google for: "Verdict Picks 30,000 Pa?! The Biggest Number on the Robot Vacuum Box"`
- ep9: `"Verdict Picks Grandma's New Earbuds Won't Work With Her Phone?!"`
- ep12: `"Verdict Picks Which Smart Glasses Film a Beagle? There Are THREE Kinds"`
- ep14, ep16: the same pattern; ep10: `"Verdict Picks KitchenAid KSM96 vs KSM97 vs Artisan KSM150 vs Mini (2026)"`.
Worse, a web search for "Verdict Picks" recall check (2026-12-05) returned only unrelated sports-betting "picks" sites
and no acts39.blogspot.com result; brand search is not yet a working route, so "search Google for …" may dead-end.
Meanwhile `daily/chrome-tasks.md:116-121` tells the owner to pin a *different* text ("Full review, today's price and the
safety check: <URL>"), and the script skips posting if any Prof H Lab comment already exists
(youtube_comment.py:59-60), so whichever lands first wins.
**Fix:** one template, set per Short, no Google step until a brand search is verified:
```python
def text_for(name, e, queue):
    q = e.get("ask") or "Which model are you looking at? Drop the model number 👇"
    lead = ("⚠️ Is yours on the recall list? Flip it over and check the model number."
            if "recall" in e.get("post", "") else "📊 The full table, every source and the price worth paying:")
    return f"{lead}\n👉 Tap Prof H Lab (above) → the Verdict Picks link.\n\n{q}"
```
with an optional `"ask"` per entry in `shorts/youtube-ids.json` (e.g. ep14: "iPhone or Android at your house? 👇").
Change `daily/chrome-tasks.md` items to "Pin the Prof H Lab comment the script posted" instead of a second text.
Once Google shows the blog for "Verdict Picks <topic>" (check by hand), add the search line back with a short
`"search"` field per entry ("Verdict Picks AirTag", "Verdict Picks Owala").

### M9. The brand split: an AI-tools channel that now posts grandma cartoons
The channel is named Prof H Lab (@profhlab), joined Aug 29, 2026, and still shows 11 AI Shorts, 2 AI long-forms and four
AI playlists next to the Toon content. Every CTA asks a shopper to "tap Prof H Lab"; when they do, the channel page
mixes "Which chatbot should you actually pay for?" with KitchenAid mixers, and the blog brand (Verdict Picks) appears
only in the description. The new description (chdesc.py) also ends with "More from Prof. H: https://profhlab.com", an
AI-tools site, as the last thing a shopper reads. With 4 subscribers and 1,909 lifetime views there is almost nothing to
protect, so this is the cheapest moment to fix it.
**Fix (owner decision; recommended order):**
1. Set the 13 AI videos to Unlisted (keeps their links working for profhlab.com) and remove the four AI playlists from
   the channel home (Studio → Customization → Layout). Or move them to a separate Prof H Lab channel.
2. Rename the channel display name to **"Verdict Picks"** (or "Verdict Picks Toon") so the name under every Short is
   the name the narrator says; keep @profhlab as the handle or switch to a @verdictpicks-style handle if free.
   Then every CTA becomes "Tap **Verdict Picks**, then the link." If the owner wants to keep "Prof H Lab", use
   "Prof H Lab · Verdict Picks" (YouTube shows the full display name under the Short).
3. Channel home: featured section = "Verdict Picks Toon" playlist first, then a "Recall alerts" playlist (M11).
4. Channel links: keep "Verdict Picks reviews" first (it shows in the header); add "Recall Check" second; put
   profhlab.com third, labelled "Prof H Lab (AI explainers)", or drop it if the AI videos are unlisted.

**Proposed channel description** (replaces chdesc.py's text; first two lines are what shows in the header):
```
Short cartoons about the buying traps nobody prints on the box: recalled model numbers, gadgets that don't fit your phone, and "deals" that aren't.

Every number comes from a named, dated source: CPSC recall notices, independent lab tests (America's Test Kitchen, Consumer Reports and others), maker manuals and store prices. The full tables, every source and our free Recall Check are on Verdict Picks:
👉 https://acts39.blogspot.com
🔎 Recall Check: https://acts39.blogspot.com/p/recall-check.html

New Shorts every day. Characters are fictional; art and voices are AI (Google Gemini). Not sponsored by any brand. Verdict Picks contains Amazon affiliate links: as an Amazon Associate it earns from qualifying purchases.
```
Changes from today's text: leads with what the viewer gets instead of "Prof H Lab is the data-check studio…"; drops
"60-second" (the Shorts are 36-45 s); discloses AI voices, not only art; drops the profhlab.com line (move it to the
channel links if kept).

---

## MINOR

### m1. README contradicts itself on cadence
`daily/README.md:89` heading says "one video a day (owner rule, 2026-12-05)", the same paragraph says two Shorts a day
at 11:00 and 18:00. The Korean note in `daily/chrome-tasks.md` (above task 10) also says "하루 한 편씩". Fix after the
owner confirms the cadence below.

### m2. "uploaded" is the publish date
`scripts/youtube_schedule.py:76` writes `"uploaded": t.date()` where `t` is the publish time, so Season 2 shows
"uploaded": "2026-12-06" though it was uploaded Dec 5, and README's five-day long-form rule counts from it. Fix:
`"uploaded": datetime.date.today().isoformat(), "publish_at": utc`.

### m3. Synthetic-content flag vs. Studio instructions
`scripts/youtube_upload.py:62` sends `"containsSyntheticMedia": False` (defensible: YouTube's label is for realistic
altered content, and these are clearly cartoons), while `daily/chrome-tasks.md` items 11-14 say "altered/synthetic
content: yes (AI art)". Pick one and write the reason once; keep the description and on-screen disclosure either way.

### m4. Tags in eight scripts
Every Short carries Korean, Japanese, Chinese, German and French tags (e.g. ep8 `'손난로 리콜', '充電式カイロ リコール'`).
Tags carry little weight on YouTube and these point at markets that cannot use the links. Keep 8-10 English tags and one
or two Spanish.

### m5. Playlist adds can be automated
README and chrome-tasks treat the playlist as a Studio-only task; `playlistItems.insert` exists in the Data API (50
units). Add it to the scheduler after `record(...)` so only the related video and the pin remain manual.

### m6. Verify the schedule actually goes public
ep4 (11:00 NY) and ep8 (18:00 NY) are due 2026-12-06. Check https://www.youtube.com/@profhlab/shorts after 11:05 NY;
if ep4 is not there, the API client's uploads are locked private and every scheduled upload needs a Studio fix.

---

## Answers to the specific questions

**Posting times for a US audience.** For Shorts, publish time is a small lever: the feed keeps testing a Short for days,
and who sees it is decided mostly by the language, topic and early viewer response. Still, the current slots are not
ideal: 11:00 New York is 23:00 in Jakarta (prime time for the largest current audience) and 08:00 on the US West Coast.
Use **one daily slot at 17:00 New York** (14:00 Pacific, after school/work on the East Coast, early-morning in Jakarta
and Tashkent): `opt("--short", "17:00")` in `scripts/youtube_schedule.py:69`. Then check Studio → Analytics → Audience
→ "When your viewers are on YouTube" after three weeks and move the slot to the US peak it shows.

**Does 2/day hurt?** Not algorithmically: YouTube judges each Short on its own response and does not penalize frequency
(and with 4 subscribers there is no subscriber feed to saturate). The costs are practical: every Short needs two Studio
tasks (related video, pin) that are the only working bridge to the blog, and two a day doubles that load for the owner;
2 × ~4,100 units leaves no quota for a long-form, comments or playlist inserts; and production is one comic a day
(README section 4), so the backlog empties by Dec 11 anyway. Recommendation: keep 2/day until the gift-season backlog
(ep9-ep17 minus ep11) is out by Dec 11, then **1/day at 17:00 NY**. Spend the effort on the first two seconds and on
cutting Shorts to 20-30 s; one Short with 80% viewed-vs-swiped beats two at 30%.

**Playlist / related-video setup.**
- Related video for every Short = the season long-form that contains it (ep8-13 → Season 2 LIigQEAgJ8s; ep14-17 → Season
  2 until Season 3 exists, then Season 3). The long-form's description has clickable links to each guide; this is the
  only one-tap path from a Short to a clickable link. Make its first description line the blog link (today it starts
  with copy; `season2-youtube.json` description line 1).
- Playlists: "Verdict Picks Toon" (all Toon videos, featured first on the channel home) and a new "Recall alerts"
  playlist (Ep2 heater, Ep8 hand warmers, future recall episodes). Recalls are the channel's strongest hook (Ep2 = two
  thirds of Toon views), US-only by nature (CPSC), and they lead to Recall Check, the blog's repeat-visit page. Make
  "recall of the week" a recurring Short.
- Remove the AI playlists from the channel home (M9).

**Getting Shorts viewers to the blog**, in order of what actually works today:
1. **Channel header link** (exists: "Verdict Picks reviews" → acts39.blogspot.com). Every spoken and pinned CTA should
   point here with the exact words "Tap Prof H Lab (or the new channel name) → the link". Add `?utm_source=youtube&utm_medium=channel_link`
   if the blog gets an analytics tool that reads UTMs; Blogger stats will at least show youtube.com as the referrer.
2. **Related video → long-form → clickable description links** (set in Studio for every Short; see the playlist answer above).
3. **Pinned comment** that repeats step 1 and asks one question (M8). Replies are also an engagement signal.
4. **On-screen band** moved into the safe zone (M2). "acts39.blogspot.com" is hard to remember; a short custom domain
   (owner decision pending; verdictpicks.com is taken) would make the on-screen URL usable.
5. **A reason to click**: "the full recall list, searchable by model number" (Recall Check) or the Saturday "Buy or
   Wait" email once the Kit form exists. A concrete tool converts better than "the full review".
6. **Not yet:** Google brand search (no blog result for "Verdict Picks" recall check on 2026-12-05) and YouTube Shopping
   affiliate links (need YouTube Partner Program membership first).

---

## What is good and should stay
- **Recall and safety stories.** The format's best performer (Ep2) and the most defensible content: US-specific, sourced
  to CPSC, with a real tool (Recall Check) behind it.
- **"Facts in this Short" with named, dated sources** in every description (e.g. ep8 cites recall numbers 26-659,
  27-009, 27-011; ep17 cites the Yale-led study and Mayo Clinic). This is the channel's credibility and matches the brief.
- **Disclosures** (Amazon Associate, not sponsored, AI art, fictional characters) in every description.
- **Season long-forms as the clickable hub** for the Shorts, with real chapters (season2-youtube.json) and per-episode
  guide links.
- **Private-then-scheduled uploads** (youtube_schedule.py), the posts and Toon page waiting for `publish_at` so a private
  video is never embedded, and the quota-safe `finished: false` resume.
- **Using the owner's own Analytics** instead of global YouTube-user rankings to revisit the language choice
  (youtube-caption-languages-2026-12.md, second half). Keep the monthly re-check, but run it on US share and US average
  view duration, not total views.
- **Consistent cast** (Grandma June, Jo, Sam, Vera, Biscuit). Recurring characters are a real Shorts asset; lead with
  them in danger or surprise, not in set-up.
