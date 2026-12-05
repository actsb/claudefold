# 07: Reddit and Pinterest review (2026-12-05)

Reviewer: community-marketing review (Reddit and Pinterest, US consumer niches). Files reviewed: `daily/reddit-drafts-2026-12.md`, `pinterest/pins-2026-12.md` (and the 09–11 sheets for format), `pinterest/feed.xml`, `pinterest/feed-state.json`, `scripts/quick_pins.py`, `scripts/make_pin.py`, `scripts/cover_bright.py`, `scripts/pinterest_pins.py`, `.github/workflows/pinterest-feed.yml`, `daily/pinterest-setup.md`, and the text of the 10 winter posts (`posts/*/post.html`). No file other than this report was changed. Nothing was posted, pinned or published.

## How the sources were read (and what was blocked)

* **Reddit was unreachable from this environment.** `https://www.reddit.com/r/<sub>/about/rules.json` returned HTTP 403 for all five subreddits (Frugal, HomeImprovement, YouShouldKnow, BuyItForLife, smarthome; 189,908-byte block page each). `old.reddit.com/.../about/rules`, `old.reddit.com/.../rules.json`, `api.reddit.com/.../about/rules` and `www.reddit.com/r/Frugal/wiki/index.json` also returned 403. WebFetch refuses `www.reddit.com` and `redditinc.com`, and `support.reddithelp.com` returned 403. I did not route around the block through Reddit mirror front-ends.
* So the rules below come from **web-search extracts** (some of them are third-party mirror copies of the subreddit rules and wikis) and two **third-party rule summaries** (Thread Otter, checked Sept–Oct 2026; Hive Index). Each rule carries a confidence level. **The owner must open each subreddit's sidebar and Rules page on the day of posting.** The rewrites below are built to survive the strictest reading of each sub's rules: no links to our site, and no affiliate links anywhere.
* Pinterest: `help.pinterest.com` (auto-publish from RSS) was read through WebFetch. Pinterest Trends needs a login and was not checked, so the keywords below come from the posts' own wording plus common query phrasing. They are not measured search volumes.

---

## Findings, ranked

### BLOCKER

**B1. Reddit draft 1 (r/Frugal) would be removed, and could get the account banned, because of its last line.**
`daily/reddit-drafts-2026-12.md:32`: *"Disclosure: I run a small review site, Verdict Picks … (it has affiliate links): https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html"*.
Copies of the r/Frugal rules in search results say the sub is not "a market or test audience for your blog, site, service, product, or channel". The rule names blogs, channels and stores you own, says "this isn't the sub for links" (referral and affiliate links included), and the wiki asks for no "blog spam … links to products". Disclosing the link is honest, but the disclosure doesn't make the link allowed. Our page carries Amazon affiliate buttons, so the link falls under both rules.
**Fix:** post with no link and no mention of the site (rewrite R1 below). If someone asks for sources, reply with the primary sources (EPA, RTINGS, the Levoit manual, the Walmart listing), not with our page. Line 9's fallback ("put 'Source: Verdict Picks (my site)' in the first comment") does not apply to r/Frugal and should say so.

**B2. Reddit draft 2 (r/YouShouldKnow) would be removed on format and on self-promotion.**
`daily/reddit-drafts-2026-12.md:41-50`: the body has no **"Why YSK:"** section. r/YouShouldKnow's Rule 2 requires one in every post body, typed exactly that way. The moderators announced strict enforcement in August 2020 (mirrored mod post "YSK we will be more strongly enforcing rule 2"). Line 50 also links our own page, and the rule copies list "No self promotion".
**Fix:** rewrite R2 below. The title starts with "YSK:", the body has a "Why YSK:" line, and the only links are the three CPSC notices.

### MAJOR

**M1. Draft 1 mislabels the three-winter totals as water ("jug") costs.**
`daily/reddit-drafts-2026-12.md:23-26` puts "Over three four-month winters: $432 or more on cool mist, about $800 on warm mist" under the heading "The jug math", right after "$130 a month" for warm mist around the clock. In the post, those totals are the **unit's price plus 12 months of water and electricity at 8 hours a day**. The post says: "We added the price seen on December 2, 2026 to 12 months of water, wicks or pads and electricity at 8 hours a day" (post text, "Which humidifier is cheapest to run over three winters?"), and its table shows "$432–$451 +". A Frugal reader who multiplies $130 × 12 gets $1,560 and will call the post wrong in the first comment. The same applies to "$95 to $140 … wicks included" (line 28): that figure includes the $49.95 unit price.
**Fix:** in R1, show monthly water costs only (8 h cool $26, 8 h warm $43, 24 h warm $130). If a three-winter figure is used at all, say "unit price + 12 months of water/wicks and electricity at 8 h a day".

**M2. Draft 2's alternative venue, r/HomeImprovement, is off-topic for hand warmers.**
`daily/reddit-drafts-2026-12.md:36` "r/YouShouldKnow (or r/HomeImprovement if its rules allow PSAs)". r/HomeImprovement is for home projects. A pocket hand-warmer recall isn't one, and the post would be removed as off-topic before anyone looked at the self-promotion question.
**Fix:** use r/YouShouldKnow only. After that, use the reply template in §2.4 in existing hand-warmer threads (winter sports, hunting, commuting); don't make new posts there.

**M3. The Pinterest pipeline cannot carry a second pin for the same post, and the feed has run out.**
* `scripts/quick_pins.py:48-52` keeps one pin per post link ("the newest draft wins"). `:105` and `:109` key `feed-state.json` by the link, and `:116` builds the guid as `link#pin`. If a session adds a second entry for an existing post in today's format, it **replaces** the original card on `quick-pin.html` and is **never released**, because the link is already in `feed-state.json`.
* Running `quick_pins.entries()` against `feed-state.json` gives **48 entries, 47 released, 0 waiting**. The one held back is the stale Prime Big Deal Days pin. From now on the daily workflow (`.github/workflows/pinterest-feed.yml`, `--release 3`) releases only the pin for each new post, which is about 3 a week at the queue's pace.
**Fix (choose one):**
* **A. No code change (use now).** Give each fresh pin a unique tracked link, for example `…/humidifier-distilled-water-cost-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=humidifier-2`. The live page answers 200 at that URL and carries `<link rel='canonical' href='…humidifier-distilled-water-cost-2026.html'/>` (checked 2026-12-05), so search engines see a single page. Today's code then treats each fresh pin as a new item. The catch: release order is "newest file first, bottom entry first" (`quick_pins.py:36-37`), so the session should add each week's entries in the order they should go out. Every entry in §3.4 uses this form.
* **B. Small code change (later).** Key by image, add a release date and a 7-day gap per post. Patch for `scripts/quick_pins.py`:
  ```python
  def key(e):
      """feed-state key; a post's first pin (pin.png) keeps its bare link so feed-state.json history still matches."""
      stem = pathlib.Path(e["img"]).stem
      return e["link"] if stem == "pin" else f'{e["link"]}#{stem}'
  # entries(): add  "after": field(block, "Release after"), "board": field(block, "Board")
  #            dedupe with  if key(e) not in seen: seen.add(key(e)); uniq.append(e)
  # feed():
      today_d = datetime.date.today(); today = today_d.isoformat()
      recent = {k.split("#")[0] for k, d in state.items() if (today_d - datetime.date.fromisoformat(d)).days < 7}
      due = [e for e in es if not e["stale"] and key(e) not in state and (e["after"] or today) <= today]
      due.sort(key=lambda e: (bool(e["after"]), e["after"]))      # new-post pins first, then fresh pins by date
      for e in due:
          if release <= 0: break
          if key(e) != e["link"] and e["link"] in recent: continue  # same post pinned in the last 7 days
          state[key(e)] = today; recent.add(e["link"]); release -= 1
      # item loop: use key(e) wherever e["link"] is used as a state key;
      # guid: f'{e["link"]}#{pathlib.Path(e["img"]).stem}'  (equals today's link#pin for pin.png)
  ```
  Optional: per-board feeds. Pinterest's help page says "You can add as many RSS feeds as you want, as long as they match your claimed website", and each feed can go to "a different board". Write one feed per `**Board**` value (`feed-winter-home.xml`, `feed-winter-car.xml`, `feed-recalls.xml`), keep `feed.xml` for entries with no Board, and keep the release budget at 3 a day across all feeds.

**M4. `make_pin.py` writes only one pin image per post.**
`scripts/make_pin.py:4-5` and `:18` (bright: `cover_bright.pin(d, cfg, spec)`) write only `images/pin.svg`, so there is no file for a second design.
**Fix:** add a `pins` array to `cover.json` and loop over it:
```python
for v in cfg.get("pins", []):            # fresh designs: {"id": "pin-2", "title": [...], "pin": [...], "products": [...], "alt": "..."}
    (d / "images" / f'{v["id"]}.svg').write_text(cover_bright.pin(d, {**cfg, **v}, spec), encoding="utf-8")
```
Then render each one with `scripts/render_png.mjs` to `pin-2.png` and so on. Every design in §3.4 fits the bright template as it stands: up to 3 title lines, 3 bullets, and up to 3 product tiles chosen from that post's `cards.json` ids.

**M5. The live Dreo pin still sells the heater without the recall warning.**
The Dreo pin went into the feed on 2026-10-17 (`feed-state.json`) and says "Is the $50 Dreo oscillating heater worth it?" (`pinterest/pins-2026-10.md`, Dreo entry). On 2026-10-29 the CPSC recalled a different Dreo heater, the DR-HSH015 (about 338,800 units, fire and burn hazard, CPSC 27-054). The post now says so; the pin does not.
**Fix (owner, by hand in Pinterest, since RSS pins can't be edited from the feed):** add to the description: "Check the label first: Dreo's DR-HSH015 was recalled Oct 29, 2026 (CPSC); the Atom One DR-HSH004 reviewed here is not in that recall." Fresh pin D2 below leads with the recall check.

**M6. Today's NOCO verdict box gives a recharge interval the post contradicts.**
`brand/verdict-boxes.json:17`: `"Upkeep", "Recharge it twice a year, or it won't be there when the battery dies."` (added in commit 514fb32 today). The same post says "Check the charge every two to three months" (key takeaways and FAQ) and "GOOLOO says every three months; NOCO gives no interval we could find". The winter car kit post says "charge it every month or two". A pin or Reddit reply built from the box would repeat the wrong interval.
**Fix:** replace the line with `"Upkeep", "Check the charge every 2 to 3 months and after each jump (GOOLOO says every 3 months; NOCO gives no interval)."` and rebuild that post.

**M7. Nothing confirms that Pinterest is actually creating pins from the feed.**
The only evidence is `daily/traffic-log.md:6` ("Pinterest RSS feed releasing pins daily since 11-16"), and that describes our side of the pipeline. No log records the owner claiming the site or connecting the feed, and no pin count or Pinterest referral figure appears anywhere. Pinterest's help page says feeds must "match your claimed website". Our feed lives on `actsb.github.io` and the pins link to `acts39.blogspot.com`.
**Fix (owner, 2 minutes):** open the Pinterest profile and count the pins on "Best of Amazon 2026" (47 are expected), then look at Settings → Bulk create Pins → Auto-publish for errors. If the board is empty, connect the feed again, or use `https://acts39.blogspot.com/feeds/posts/default?alt=rss` as `daily/pinterest-setup.md` already suggests. Do this before investing in fresh pins.

### MINOR

* **m1. Paid-link disclosure is missing from 31 of 48 pin descriptions, including both December pins** (`pinterest/pins-2026-12.md:13, :29`). The November pins carried "Amazon links in the guide are paid links". The October strategy research cites FTC guidance that names Pinterest (`research/strategy-2026-10-traffic.md:176`). **Fix:** end every new description with "The guide has paid Amazon links." (all entries in §3.4 do).
* **m2. About 20 released pins quote a dollar figure with no store or date.** For example, `pins-2026-12.md:13` has "$1.37 a gallon" with no "Walmart, Dec 2, 2026". The Black Friday best-sellers pin says "AirPods Pro 3 at $179.99, AirTag at $18, Roomba 105 at $149"; the post gives Target, Best Buy and Walmart. That breaks the brief's "every number attributed and dated" rule. **Fix:** new pins name the store and date for every price (§3.4 does). The owner can edit the old ones in Pinterest when convenient, starting with the winter pins.
* **m3. The stale-sale check only knows Prime Big Deal Days** (`scripts/quick_pins.py:26`). Six Black Friday or Cyber Monday pins are past their moment, and `quick-pin.html` doesn't flag them. **Fix:** add `(re.compile(r"Black Friday|Cyber Monday", re.I), datetime.date(2026, 12, 1))` to `ENDED`.
* **m4. The approval rule in `pins-2026-12.md:5` doesn't match how the feed works.** It says "a pin goes live only after the owner chooses it", but `quick_pins.py:105` releases every entry to the RSS feed with no `**Approved**` field. **Fix:** add "RSS feed: once the owner has connected it, every entry here goes out automatically, 3 a day. The Approved field applies to the API workflow only."
* **m5. The board name is tied to the year, and there is only one board.** "Best of Amazon 2026" will look stale in January, and safety, car and home pins all land in it. **Fix:** see the boards plan in §3.2.
* **m6. Safety pins end in sales hashtags.** The hand-warmer and heated-blanket recall pins end in `#amazonfinds`, which reads like a sales pitch on a safety warning. **Fix:** recall pins use no shopping hashtag, and every pin puts its keywords in the first sentence (§3.4).
* **m7. `feed.xml` gives the wrong image size.** The `media:content` tag says `width="1000" height="1500"` (`quick_pins.py:120`), but the PNG files are 2000×3000 and about 3.3 MB. The ratio is the same, so pins are unaffected. Optional: write the real size, or serve a JPEG to cut the weight.
* **m8. Some Reddit house rules in the drafts file are too loose.** `reddit-drafts-2026-12.md:10` says "a few days" of commenting first. Make it two to three weeks of genuine comments, and keep at least 9 non-promotional contributions for every post about our topics (the 9:1 guidance Reddit is widely quoted as giving, secondhand). `:11` says "never cross-post the same text the same day". Make it: never post the same text in two subs at all, because Reddit's spam filters match repeated text across communities. Flair names ("Discussion", "PSA / Safety") couldn't be verified, so use whatever flair the sub offers.

---

## 1. Subreddit rules (as far as they could be read on 2026-12-05)

| Sub | What the rules say (source) | Confidence | Fit for us |
|---|---|---|---|
| r/Frugal | No self-promotion: not "a market or test audience for your blog, site, service, product, or channel", and that explicitly covers your own blog, YouTube channel or store. No referral or affiliate links: "this isn't the sub for links". The wiki asks for no "blog spam … links to products". Product links belong in the sister sub r/FrugalShopping (search-result copies of r/Frugal/wiki/rules and the wiki index). | Medium: the same wording turned up in several copies | **Good fit** for running-cost maths posted with **no link** |
| r/HomeImprovement | Text posts only (Hive Index). Promotion only with moderator permission or in designated threads (Thread Otter, Oct 2026, a third-party classification) | Low | **Poor fit** for both drafts. Use comment replies in humidifier and space-heater threads |
| r/YouShouldKnow | Title starts "YSK". The body must include "Why YSK:" (Rule 2, strictly enforced since Aug 2020). No anecdotes. "No self promotion" appears in rule copies. Posts must be true and not misleading | Medium for the format rules, low for the rest | **Good fit** for the hand-warmer recall PSA |
| r/BuyItForLife | Posts need flair, and requests need the request flair. Affiliate and referral links are banned in one copy and "must be disclosed" in another. "Not a place to advertise your business" (search-result copies) | Low to medium | **No current post fits.** Use it later for the queued "what fails first" posts (§2.5) |
| r/smarthome | Its own rules weren't retrievable. Its sister sub r/homeautomation bans spamming "your blog, website, YouTube channel, company, or product", with a ban and no warning (search-result copy of r/homeautomation/wiki/rules) | Low | **Good fit** for a no-link discussion of subscription costs (doorbells, Alexa+, cameras) |
| Reddit sitewide | Spam is defined by behaviour: accounts that contribute mainly links to things they own or benefit from (Reddit Help, quoted secondhand). The 9:1 ratio is widely cited but unofficial. Subreddit rules can only be stricter than sitewide ones | Low to medium | Build the account on comments and keep the profile's website link. Never post Amazon links on Reddit (owner proposal C) |

**What Reddit can and can't do for the site.** With no links allowed, these posts will send almost no clicks. Their value is that they build the account's reputation, show which questions real buyers ask (feed those into the queue), and give our verified numbers a public, sourced home that Google and AI answers often surface. Don't measure them by referral visits.

---

## 2. Reddit, post by post

### 2.1 Draft 1: humidifier distilled-water cost → r/Frugal

**Verdict as written:** would be removed (B1). It also mislabels the three-winter totals (M1).
**Checked against the post:** $1.37 a gallon (Walmart Great Value, Dec 2, 2026), 300 and 500 mL/h, 0.63 and 3.17 gal a day, $26 and $130 a month, wicks $4–$16 a month, RTINGS "no noticeable increase" for evaporative units, Mayo 30–50%, EPA "never above 50%", and condensation as the sign to turn it down. All of these are in the post and correct. "A $10–12 hygrometer" has no store or date in the post either, so it is dropped below.

**Rewrite R1 (r/Frugal, no link, no site mention):**

> **Title:** The EPA says ultrasonic humidifiers should get distilled water. For one popular 6-liter model that's about $26 to $130 a month in jugs; wick humidifiers run on tap water
>
> The EPA tells owners of ultrasonic and impeller humidifiers to use low-mineral water such as distilled, because those types mist tap-water minerals into the room as "white dust." I wanted to know what that advice costs, so I ran the numbers for the Levoit LV600HH (6 L, max outputs from its manual) with Walmart's Great Value distilled water at $1.37 a gallon (price seen Dec 2, 2026):
>
> * Cool mist, 8 h a night: 300 mL/h × 8 h = 2.4 L ≈ 0.63 gal a day ≈ 19 gal a month → **about $26/month**
> * Warm mist, 8 h a night: 500 mL/h × 8 h ≈ 1.06 gal a day → **about $43/month**
> * Warm mist, around the clock: 500 mL/h × 24 h ≈ 3.17 gal a day → **about $130/month**
>
> Those are max-output figures, so a lower setting uses less.
>
> The tap-water option is an evaporative (wick) humidifier: a fan pushes air through a wet wick and the minerals stay in the wick, which is why the makers' manuals say tap water is fine. In RTINGS' white-dust study (updated Oct 1, 2026), evaporative units on tap water showed no noticeable rise in fine dust, while an ultrasonic on moderately hard tap water went past 50 µg/m³ within 35 minutes. You pay for wicks instead: roughly $4 to $16 a month depending on the model and how often you swap them (makers' prices, Dec 2, 2026). With hard water the wicks crust up faster.
>
> Before buying anything: a cheap hygrometer tells you whether you need one at all. Mayo Clinic says aim for 30–50%, the EPA says don't go above 50%, and condensation on the windows means turn it down. The EPA also says to clean any type every third day.
>
> Has anyone kept an ultrasonic on tap water and lived with the dust, or found a cheaper way to add humidity?

*Owner notes:* use whatever flair the sub offers (household, energy or discussion). If asked "source?", reply with the EPA humidifier page, the RTINGS white-dust study, the LV600HH manual and the Walmart listing. Don't name our site or the HEV320B "top pick": without a link there is no affiliate connection to disclose, so keep it that way. **When:** now, Tue–Thu morning US Eastern, while heating season is new.

### 2.2 Draft 2: hand-warmer recalls → r/YouShouldKnow only

**Verdict as written:** would be removed (B2). The r/HomeImprovement alternative is off-topic (M2).
**Checked against the post:** 1,582,500 units (OCOOPA about 1.5 million, No. 26-659, Jul 30; HotHands electric about 77,000, No. 27-011, Oct 1; Gobi Heat about 5,500, No. 27-009, Oct 1), the eight model numbers, UT3053 under two brands, disposal per the OCOOPA notice, FAA, and the CPSC charging advice. All correct. The disposal advice in the corrected draft is the right way round.

**Rewrite R2:**

> **Title:** YSK: about 1.58 million rechargeable hand warmers were recalled in the US in 2026, and you check yours by the model number on the bottom, not the brand on top
>
> Three CPSC recalls this year: OCOOPA (about 1.5 million, July 30), the electric HotHands warmer (about 77,000, Oct 1) and Gobi Heat (about 5,500, Oct 1). They cover eight model numbers, printed on the underside of the warmer:
>
> **UT3053 · UT3056 · ZLS-118 · ZLS-118S · ZLS-118D · H01 · H01(PD) · H163650**
>
> UT3053 was recalled under two brand names (OCOOPA and Gobi Heat), and Kobayashi's recall page says its electric HotHands unit shares the battery and electrical components with the OCOOPA units, so the logo on top doesn't settle it. The disposable air-activated HotHands packets are not part of the recall.
>
> If yours matches:
> 1. Stop using it and don't charge it again.
> 2. Follow the refund steps in the CPSC notice for your brand (links below).
> 3. Don't put it in the trash, curbside recycling or a store's battery drop box (the OCOOPA notice says so). Take it to a household hazardous waste site, and call ahead.
> 4. Don't fly with it: the FAA says damaged or recalled lithium batteries must not go on a plane.
>
> For any rechargeable warmer: charge it while you're awake and nearby, never overnight, and on a hard surface, not on a bed or under a pillow (CPSC lithium-ion advice).
>
> **Why YSK:** these are lithium-ion devices people charge on nightstands and carry in pockets. For the OCOOPA units alone the CPSC counted 1,480 overheating reports, 15 fires, 350 burn injuries and one death, and the recalled design is a magnetic two-piece warmer that looks like many others sold under other names. Checking takes ten seconds.
>
> Sources (CPSC): [OCOOPA, Jul 30, 2026](https://www.cpsc.gov/Recalls/2026/OCOOPA-Direct-Recalls-1-5-Million-Rechargeable-Hand-Warmers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards-One-Death-Reported-Imported-by-Shenzhen-Street-Cat-Technology) · [HotHands electric, Oct 1](https://www.cpsc.gov/Recalls/2027/Kobayashi-Recalls-Rechargeable-Hand-Warmers-Due-to-Risk-of-Serious-Injury-from-Fire-and-Burn-Hazards) · [Gobi Heat, Oct 1](https://www.cpsc.gov/Recalls/2027/Gobi-Heat-Recalls-Rechargeable-Hand-Warmers-Due-to-Risk-of-Serious-Injury-from-Fire-and-Burn-Hazards)

*Owner notes:* the three URLs are copied from our post's source links (`posts/2026-11-rechargeable-hand-warmer-recalls-2026/post.html`). Open each one before posting. **When:** the first cold-snap week of December.

### 2.3 New Draft 3: video doorbells → r/smarthome (no link)

Fits the sub's long-running "no cloud, no subscription" thread. All figures come from `posts/2026-11-video-doorbells-without-a-subscription` (prices read Nov 11, 2026). **Re-check every price on the day you post, because the holiday sales have since changed them, and change the dates to match.**

> **Title:** I added up 3 years of video-doorbell costs including the plan you need to keep video. The $39.99 Ring came to $189.96 (Nov 11 prices)
>
> I wanted the real cost of a doorbell that saves video, so I added three years of the cheapest plan that keeps recordings to each doorbell's price (store and maker prices I saw on Nov 11, 2026):
>
> * Ring Battery Doorbell, $39.99 (Target / ring.com) + Ring Solo at $49.99 a year → **$189.96**; with Ring Pro → **$639.96**
> * eufy Video Doorbell E340, $119.99 at Target, records to 8 GB inside the doorbell (eufy says about 90 days of clips) → **$119.99**
> * Tapo: $130–$160 · Reolink PoE: $150–$180 · Aqara: $175–$205 · Nest with Premium: $499.99
>
> Without a plan, Ring still gives you live view, two-way talk and motion alerts (ring.com); saved video and person alerts are what you pay for.
>
> The catch with every battery doorbell: owners at busy doors report weeks of battery, not the months the makers claim, and "wired" mode on the eufy, Ring and Aqara battery models only trickle-charges.
>
> What are you running without a subscription, and how has local storage held up?

*When:* Dec 26 to Jan 5, when people install doorbells they were given. Never post the same text in r/homeautomation.

### 2.4 r/HomeImprovement: comments only, no posts

Use these when someone asks in an existing thread. No link.

* *Humidifier / white dust:* "If it's an ultrasonic, the white dust is your tap water's minerals. The EPA says to use distilled in those, which runs about $26 a month for a 6-liter unit at 8 h on cool mist (Walmart's $1.37 a gallon, Dec 2026). A wick/evaporative unit keeps the minerals in the wick, so tap water is fine. Check a hygrometer first and keep it at or under 50%."
* *Space heater on a power strip:* "CPSC says never plug a space heater into an extension cord or power strip: straight into the wall, 3 feet clear of drapes, furniture and bedding. And check the model label: Dreo's DR-HSH015 was recalled Oct 29, 2026."

### 2.5 r/BuyItForLife: later, with the "what fails first" posts

None of today's posts is a buy-it-for-life story. The queued "Electric Kettles That Last" (2026-12-28), "Why Dehumidifiers Fail After Two Years" (2027-01-08) and "Breville … What Fails First" (2027-01-27) are. When they are published, post a text discussion with no link: "I read N warranty terms and owner reports for X; here is what fails first, and which models sell the part". Use only the counts and sources in the post, and ask owners for their own long-run experience. Meanwhile, answer request-flair threads (jump starters, heaters) with the engine-size rule and the recall check. No links.

### 2.6 Posting calendar (one account, at least a week between promotional posts)

| Date | Sub | Post |
|---|---|---|
| Dec 8–20 | all five | Comments only: build history (at least 9 helpful comments per promotional post) |
| Dec 9 or 10 | r/YouShouldKnow | R2 hand warmers |
| Dec 16 or 17 | r/Frugal | R1 humidifier |
| Dec 28–Jan 5 | r/smarthome | Draft 3 doorbells (re-check prices first) |
| Jan 12–16 | r/Frugal | Optional second post, at least 3 weeks after R1: "heat the person, not the room". A queen heated pad is about 17¢ per 8-hour night and a 1,500 W heater about $2.18 at 18.16¢/kWh; the same heater night is $1.53 in Nevada and $5.66 in Hawaii (EIA, Aug 2026; `posts/2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost`). No link |

---

## 3. Pinterest fresh-pin plan for January–February search

### 3.1 State today
* One pin per post, 48 drafted, 47 already in the feed (M3). The workflow will release only the pins for new posts from here.
* Pinterest treats Pins with the same image and URL as one (`research/strategy-2026-10-traffic.md:182`). Its definition of fresh is "images or videos that they haven't seen before" (Pinterest, as quoted by Tailwind). New Pins typically get few impressions in their first days (Tailwind, a vendor). Pinterest's own planning guidance says seasonal searches build "months before" a moment ("if the moment peaks in June, launch in April"; Pinterest Business 2026 playbook). So pins meant for January and February searches should go out in December and early January.
* Limits that apply to us: RSS auto-publish allows "up to 200 Pins per day" and publishes "the oldest content on your RSS feed … first" (Pinterest help). The Commercial and Branded Content Guidelines forbid "creating affiliate Pins repetitively or in large volumes" (`research/strategy-2026-10-traffic.md:170`). The developer best practices ask apps to check for duplicate titles, descriptions and URLs (`:181`). **Plan: 24 fresh pins across 10 winter posts, at most 1 fresh pin a day (3 a day in total with new-post pins), at least 7 days between two pins for the same post, and a unique title, description, image and URL for every pin.**

### 3.2 Boards
Keep "Best of Amazon 2026" for the existing feed. Create three keyword boards and set each entry's `**Board**` field, which `scripts/pinterest_pins.py:182` already reads for the API path. For the RSS path, either use the per-board feeds in M3-B or let the owner pin these by hand from `quick-pin.html` and choose the board.

| Board | Description (for Pinterest) | Posts |
|---|---|---|
| Winter Home Comfort Tips | Heating, humidity and light for cold months: running costs per night and per month, what to check on the label, and the picks that are worth it. From Verdict Picks. | humidifier, heated pad vs heater, Dreo heater, Bedsure throw, SAD lamps |
| Winter Car Kit & Car Care | What to keep in the trunk, which jump starter fits your engine, and cold-weather tire pressure, from published tests and official checklists. | winter car kit, NOCO GB40 vs GB50, tire inflator |
| Recall Checks & Home Safety | Find the model number, match it to the CPSC notice, and know what to do next. Recalled heated blankets, hand warmers and heaters. | hand warmers, heated blankets, Dreo recall pin |

### 3.3 Calendar

| Release after | Pin | Release after | Pin | Release after | Pin |
|---|---|---|---|---|---|
| Dec 8 | H2 humidifier white dust | Dec 17 | H3 humidifier checklist | Dec 27 | B3 heated blanket safety |
| Dec 9 | P2 heat the person | Dec 18 | P3 cost by state | Dec 28 | H4 three-winter cost |
| Dec 10 | C2 car kit: what to skip | Dec 19 | C3 car kit core | Dec 29 | P4 heated pad checklist |
| Dec 11 | N2 jump starter by engine | Dec 20 | W3 warmer charging rules | Dec 30 | C4 jump pack in the cold |
| Dec 12 | T2 check tires cold | Dec 21 | N3 peak amps | Jan 2 | S4 SAD lamp: 3 checks |
| Dec 13 | W2 8 model numbers | Dec 22 | T3 bare-tool trap | Jan 5 | Q2 heated throw cost |
| Dec 14 | B2 blanket label | Dec 23 | D3 heater 3 rules | Jan 12 | Q3 throw auto-off (Valentine's lead time) |
| Dec 15 | D2 Dreo recall | Dec 26 | S3 how to use a SAD lamp | | |
| Dec 16 | S2 lux at what distance | | | | |

No pins Dec 24–25. Around **Jan 20**, the owner checks Pinterest Analytics (impressions, saves, outbound clicks per pin). The session then makes one more design for the top 3 pins only, released Feb 1–10 for late-winter storms and the tail of SAD season. Pins with no impressions after 4 weeks get no follow-up.

### 3.4 Entries (in the `pinterest/pins-2026-12.md` format, ready to paste in the order above)

Every image is a bright-template variant (M4): `title` = the 3 lines, `pin` = the 3 bullets, `products` = card ids from that post's `cards.json`. If links follow M3-A, paste each week's batch with the earliest pin **at the bottom** of the file, because the bottom entry is released first.

---

## Humidifier white dust (fresh pin 2) — `posts/2026-12-humidifier-distilled-water-monthly-cost/images/pin-2.png`

**Title**
White dust from your humidifier? It's the minerals in your tap water

**Description**
Humidifier white dust comes from tap-water minerals: an ultrasonic mists them into the room. In RTINGS' white-dust study (updated Oct 1, 2026), an ultrasonic on moderately hard tap water passed 50 µg/m³ of fine particles within 35 minutes, while wick (evaporative) humidifiers on tap water showed no noticeable rise. Our guide shows which type to buy and what distilled water costs a month. The guide has paid Amazon links. #humidifier #winterhome

**Link**
https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=humidifier-2

**Alt text**
Verdict Picks pin: humidifier white dust explained. Ultrasonic humidifiers mist tap-water minerals into the air; wick humidifiers keep them in the wick; RTINGS white-dust study, October 2026.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-08

**Image spec**
title ["White dust?", "It's your", "tap water"] · pin ["Ultrasonic: minerals go into the air", "Wick type: minerals stay in the wick", "RTINGS white-dust study, Oct 2026"] · products ["honeywell-hev320b", "levoit-lv600hh"]

---

## Humidifier checklist (fresh pin 3) — `posts/2026-12-humidifier-distilled-water-monthly-cost/images/pin-3.png`

**Title**
Humidifier checklist for winter: measure first, 30 to 50%, clean every third day

**Description**
Before you buy a humidifier for dry winter air, measure: Mayo Clinic says aim for 30 to 50% humidity and the EPA says never above 50%. Condensation on windows means turn it down. The EPA also says to clean every type every third day. Our guide adds the running cost of five humidifiers and which type runs on tap water. The guide has paid Amazon links. #humidifier #dryair

**Link**
https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=humidifier-3

**Alt text**
Verdict Picks checklist pin: use a hygrometer first, keep humidity between 30 and 50 percent, turn it down if windows fog, and clean the humidifier every third day; Mayo Clinic and EPA guidance.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-17

**Image spec**
title ["Humidifier", "checklist"] · pin ["Aim for 30–50% (Mayo Clinic)", "Never above 50% (EPA)", "Clean every third day (EPA)"] · products ["honeywell-hev320b"]

---

## Humidifier three-winter cost (fresh pin 4) — `posts/2026-12-humidifier-distilled-water-monthly-cost/images/pin-4.png`

**Title**
Cheapest humidifier to run: about $95 to $140 for three winters with a wick model

**Description**
Which humidifier is cheapest to own? We added the price seen Dec 2, 2026 to 12 winter months of water, wicks and electricity at 8 hours a day. A Honeywell HEV320B wick model comes to about $95 to $140, and a 6-liter Levoit LV600HH on distilled water to $432 or more. The table covers five humidifiers. The guide has paid Amazon links. #humidifier #savemoney

**Link**
https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=humidifier-4

**Alt text**
Verdict Picks pin: three winters of humidifier costs including the unit, water or wicks and electricity at 8 hours a day: Honeywell HEV320B about 95 to 140 dollars, Levoit LV600HH on distilled water 432 dollars or more; prices seen December 2, 2026.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-28

**Image spec**
title ["3 winters", "of humidifier", "costs"] · pin ["Wick HEV320B: about $95–$140", "LV600HH on distilled: $432+", "Unit + water/wicks + power, Dec 2026"] · products ["honeywell-hev320b", "levoit-lv600hh"]

---

## Heat the person, not the room (fresh pin 2) — `posts/2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost/images/pin-2.png`

**Title**
Heated mattress pad vs space heater: about 17¢ a night vs $2.18

**Description**
Heat the person, not the room. At the US average electricity price of 18.16¢ per kWh (EIA, August 2026), a 120 W queen heated mattress pad costs about 17 cents for an 8-hour night; a 1,500 W space heater running flat out costs about $2.18. Our guide shows the same night at your state's rate and the pad we'd start with. The guide has paid Amazon links. #heatingbill #heatedblanket

**Link**
https://acts39.blogspot.com/2026/11/heated-mattress-pad-vs-electric-blanket.html?utm_source=pinterest&utm_medium=pin&utm_content=heating-2

**Alt text**
Verdict Picks pin: an 8-hour night costs about 17 cents with a queen heated mattress pad and about 2 dollars 18 with a 1,500 watt space heater, at 18.16 cents per kWh, EIA August 2026.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-09

**Image spec**
title ["Heat the", "person, not", "the room"] · pin ["Queen heated pad: about 17¢ a night", "1,500 W heater: about $2.18 a night", "8 hours at 18.16¢/kWh (EIA, Aug 2026)"] · products ["sunbeam-pad", "dreo-atom"]

---

## Heater cost by state (fresh pin 3) — `posts/2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost/images/pin-3.png`

**Title**
What a space heater costs per night in your state: $1.53 in Nevada, $5.66 in Hawaii

**Description**
The same 8-hour night with a 1,500 W space heater costs $1.53 in Nevada (12.72¢/kWh) and $5.66 in Hawaii (47.18¢/kWh), per EIA August 2026 prices. Our guide has a 15-state table and the same night with a heated pad or electric blanket, which costs cents. The guide has paid Amazon links. #spaceheater #heatingbill

**Link**
https://acts39.blogspot.com/2026/11/heated-mattress-pad-vs-electric-blanket.html?utm_source=pinterest&utm_medium=pin&utm_content=heating-3

**Alt text**
Verdict Picks pin: an 8-hour night with a 1,500 watt space heater costs 1 dollar 53 in Nevada and 5 dollars 66 in Hawaii at EIA August 2026 electricity prices; 15-state table in the guide.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-18

**Image spec**
title ["Heater cost", "by state"] · pin ["Nevada: $1.53 a night (12.72¢)", "Hawaii: $5.66 a night (47.18¢)", "1,500 W, 8 h, EIA Aug 2026"] · products ["dreo-atom", "pelonis-oil"]

---

## Heated mattress pad checklist (fresh pin 4) — `posts/2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost/images/pin-4.png`

**Title**
Heated mattress pad buying checklist: auto-off, real watts, and the recall label

**Description**
Before you buy a heated mattress pad: look for an auto-off (the Sunbeam Restful queen has a 10-hour one in its manual), know that makers rarely print the watts, and match the model label against CPSC recalls. The controller is the part owners most often report failing. Our guide compares pads, blankets and heaters on cost per night. The guide has paid Amazon links. #heatedblanket #sleepwarm

**Link**
https://acts39.blogspot.com/2026/11/heated-mattress-pad-vs-electric-blanket.html?utm_source=pinterest&utm_medium=pin&utm_content=heating-4

**Alt text**
Verdict Picks checklist pin for heated mattress pads: check the auto-off, the wattage and the model label against CPSC recalls; the Sunbeam Restful queen pad has a 10-hour auto-off per its manual.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-29

**Image spec**
title ["Heated pad", "checklist"] · pin ["Auto-off (Sunbeam: 10 hours)", "Watts: makers rarely print them", "Match the label to CPSC recalls"] · products ["sunbeam-pad"]

---

## Winter car kit: what to skip (fresh pin 2) — `posts/2026-10-winter-car-kit/images/pin-2.png`

**Title**
Winter car emergency kit: what to skip (chains, canned sealant) and what to buy first

**Description**
Most winter car checklists pad the list. We sorted Consumer Reports, CDC, Ready.gov and AAA lists into core, worth adding and overkill. Tire chains, tow chains and canned sealant are on the longest lists; Consumer Reports says sealant "may not work well in extreme cold". Coarse sand costs about $8 against $130 to $250 for traction mats. The guide has paid Amazon links. #wintercarkit #wintersafety

**Link**
https://acts39.blogspot.com/2026/10/winter-car-emergency-kit.html?utm_source=pinterest&utm_medium=pin&utm_content=carkit-2

**Alt text**
Verdict Picks pin: winter car kit items to skip, including tire chains, tow chains and canned sealant, and coarse sand at about 8 dollars instead of 130 to 250 dollar traction mats; from Consumer Reports, CDC, Ready.gov and AAA lists.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-10

**Image spec**
title ["Winter car kit:", "what to skip"] · pin ["Canned sealant: weak in deep cold (CR)", "Sand about $8 before $130+ mats", "Buy the jump starter first"] · products ["gb40", "shovel", "mats"]

---

## Winter car kit core (fresh pin 3) — `posts/2026-10-winter-car-kit/images/pin-3.png`

**Title**
The core winter car kit: 5 things for about $80 to $90, plus a jump starter first

**Description**
The cheap core covers most bad mornings: a brush and scraper, a short shovel, a wool blanket, a headlamp and a basic first-aid kit, roughly $80 to $90 in our basket of retailer prices (October 2026), and you may own half already. Buy a jump starter first, because a dead battery is the cold-weather failure you can fix yourself. The guide has paid Amazon links. #wintercarkit #roadtrip

**Link**
https://acts39.blogspot.com/2026/10/winter-car-emergency-kit.html?utm_source=pinterest&utm_medium=pin&utm_content=carkit-3

**Alt text**
Verdict Picks checklist pin: core winter car kit of brush and scraper, short shovel, wool blanket, headlamp and first-aid kit, about 80 to 90 dollars at retailer prices in October 2026, plus a jump starter first.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-19

**Image spec**
title ["Core winter", "car kit"] · pin ["Jump starter first", "Scraper, shovel, wool blanket", "Headlamp + first aid: about $80–$90"] · products ["gb40", "subzero", "shovel"]

---

## Jump pack in the cold (fresh pin 4) — `posts/2026-10-winter-car-kit/images/pin-4.png`

**Title**
Your jump starter dies in the cold too: keep it in the cabin and top it up

**Description**
A lithium jump pack loses charge in the same cold that kills a car battery. NOCO rates the GB40 for -4°F to 122°F and for engines up to 6.0L gas or 3.0L diesel. Keep it in the cabin, not the trunk, and check its charge every month or two. Our winter car kit guide has the rest of the list. The guide has paid Amazon links. #jumpstarter #wintercar

**Link**
https://acts39.blogspot.com/2026/10/winter-car-emergency-kit.html?utm_source=pinterest&utm_medium=pin&utm_content=carkit-4

**Alt text**
Verdict Picks pin: keep a lithium jump starter in the car cabin and check its charge every month or two; NOCO rates the GB40 for minus 4 to 122 degrees Fahrenheit.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-30

**Image spec**
title ["Jump pack", "in the cold"] · pin ["Keep it in the cabin, not the trunk", "GB40 rated -4°F to 122°F (NOCO)", "Check the charge every month or two"] · products ["gb40"]

---

## Jump starter size by engine (fresh pin 2) — `posts/2026-10-noco-gb40-vs-gb50-vs-gooloo/images/pin-2.png`

**Title**
Which jump starter for your engine? NOCO GB40 vs GB50 vs GB70 size chart

**Description**
Match the jump starter to your engine, not the biggest number. NOCO rates the GB40 for gas engines up to 6.0L and diesel up to 3.0L, the GB50 for 7.0L and 4.5L, and the GB70 for 8.0L and 6.0L. Most cars and small SUVs need only the GB40 ($99.95 list at NOCO, October 2026). The guide has paid Amazon links. #jumpstarter #carcare

**Link**
https://acts39.blogspot.com/2026/10/noco-gb40-vs-gb50-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=jumpstarter-2

**Alt text**
Verdict Picks size chart pin: NOCO GB40 for gas engines up to 6.0 liters and diesel up to 3.0, GB50 up to 7.0 and 4.5, GB70 up to 8.0 and 6.0; NOCO ratings, October 2026.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-11

**Image spec**
title ["Jump starter", "by engine size"] · pin ["GB40: 6.0L gas / 3.0L diesel", "GB50: 7.0L / 4.5L", "GB70: 8.0L / 6.0L (NOCO)"] · products ["gb40", "gb50", "gb70"]

---

## Peak amps explained (fresh pin 3) — `posts/2026-10-noco-gb40-vs-gb50-vs-gooloo/images/pin-3.png`

**Title**
Jump starter peak amps: why 4,000A is not twice as strong as 2,000A

**Description**
Peak amps on a jump starter box are a marketing figure with no common test. GOOLOO's GP4000 says 4,000 peak amps, and its own manual lists 800A of cranking current. Compare the engine rating, warranty and published tests instead. Our guide matches NOCO and GOOLOO packs to engine sizes. The guide has paid Amazon links. #jumpstarter #carhacks

**Link**
https://acts39.blogspot.com/2026/10/noco-gb40-vs-gb50-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=jumpstarter-3

**Alt text**
Verdict Picks pin: jump starter peak amps are a marketing number; GOOLOO's 4,000 peak amp GP4000 lists 800 amps of cranking current in its manual; compare engine ratings instead.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-21

**Image spec**
title ["Peak amps", "are not", "cranking amps"] · pin ["GP4000: 4,000A peak on the box", "800A cranking in its manual", "Compare engine ratings instead"] · products ["gp4000", "gb40"]

---

## Check tires cold (fresh pin 2) — `posts/2026-10-tire-inflator/images/pin-2.png`

**Title**
Tire pressure light on a cold morning? How to check tire pressure the right way

**Description**
Cold nights switch on the tire pressure light. NHTSA guidance: check at least monthly, cold (before driving or after three hours parked), and set the number on the door placard, not the tire. Pressure rises about 4 to 6 psi as tires warm. Confirm with a second gauge, since no tester found every inflator gauge accurate. The guide has paid Amazon links. #tirepressure #wintercar

**Link**
https://acts39.blogspot.com/2026/10/best-portable-tire-inflator-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=tires-2

**Alt text**
Verdict Picks pin: check tire pressure cold, before driving or after three hours parked, to the number on the door placard, and confirm with a second gauge; pressure rises about 4 to 6 psi as tires warm; NHTSA guidance.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-12

**Image spec**
title ["Check tires", "cold"] · pin ["Before driving or 3 h parked", "Use the door-placard number", "Confirm with a second gauge"] · products ["x8apex"]

---

## Cordless tire inflator bare-tool trap (fresh pin 3) — `posts/2026-10-tire-inflator/images/pin-3.png`

**Title**
Cordless tire inflator trap: the cheap DeWalt, Milwaukee and Ryobi pumps come without a battery

**Description**
Tool-only tire inflators from DeWalt, Milwaukee, Ryobi, Makita and Bauer ship without a battery or charger, which can add $60 or more to the price. Own the batteries? Buy the bare tool. No cordless tools at home? Our pick is the Fanttik X8 Apex, battery built in, about $90 at fanttik.com (Oct 26, 2026). The guide has paid Amazon links. #tireinflator #cartools

**Link**
https://acts39.blogspot.com/2026/10/best-portable-tire-inflator-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=tires-3

**Alt text**
Verdict Picks pin: bare-tool tire inflators from DeWalt, Milwaukee and Ryobi come without battery or charger; the Fanttik X8 Apex has a built-in battery, about 90 dollars at fanttik.com on October 26, 2026.

**Board**
Winter Car Kit & Car Care

**Release after**
2026-12-22

**Image spec**
title ["The bare-tool", "trap"] · pin ["No battery, no charger in the box", "Can add $60+ if you own none", "Built-in battery: Fanttik X8 Apex"] · products ["m18", "dcc020", "x8apex"]

---

## Hand warmer recall: 8 model numbers (fresh pin 2) — `posts/2026-11-rechargeable-hand-warmer-recalls-2026/images/pin-2.png`

**Title**
Recalled rechargeable hand warmers: the 8 model numbers to check on the bottom

**Description**
Check the bottom of your rechargeable hand warmer. CPSC recalled these model numbers in 2026: UT3053, UT3056, ZLS-118, ZLS-118S, ZLS-118D, H01, H01(PD) and H163650 (OCOOPA July 30; HotHands electric and Gobi Heat Oct 1). UT3053 was recalled under two brands, so the logo on top doesn't settle it. If it matches, stop using and charging it. The guide has paid Amazon links.

**Link**
https://acts39.blogspot.com/2026/11/rechargeable-hand-warmer-recalls-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=handwarmer-2

**Alt text**
Verdict Picks recall pin listing eight recalled rechargeable hand warmer model numbers: UT3053, UT3056, ZLS-118, ZLS-118S, ZLS-118D, H01, H01(PD) and H163650; CPSC notices July and October 2026.

**Board**
Recall Checks & Home Safety

**Release after**
2026-12-13

**Image spec**
title ["Check the", "bottom"] · pin ["UT3053 · UT3056 · H01 · H01(PD)", "ZLS-118 · 118S · 118D · H163650", "CPSC recalls, Jul and Oct 2026"] · products []  (model-number board, no product tiles)

---

## Rechargeable hand warmer charging rules (fresh pin 3) — `posts/2026-11-rechargeable-hand-warmer-recalls-2026/images/pin-3.png`

**Title**
How to charge a rechargeable hand warmer safely (and where a dead one goes)

**Description**
CPSC's lithium-ion battery advice for rechargeable hand warmers: charge only while you're awake and nearby, never overnight, on a hard surface, not a bed or under a pillow, with the charger that came with it. A recalled warmer goes to a household hazardous waste site (call ahead), not the trash or a store battery bin, per the OCOOPA notice. The guide has paid Amazon links.

**Link**
https://acts39.blogspot.com/2026/11/rechargeable-hand-warmer-recalls-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=handwarmer-3

**Alt text**
Verdict Picks safety pin: charge a rechargeable hand warmer while awake, never overnight, on a hard surface, with its own charger; take a recalled one to household hazardous waste; CPSC guidance and OCOOPA recall notice.

**Board**
Recall Checks & Home Safety

**Release after**
2026-12-20

**Image spec**
title ["Charge it", "safely"] · pin ["Awake and nearby, never overnight", "Hard surface, not a bed or pillow", "Recalled? Hazardous waste, not trash"] · products ["thaw-2k"]

---

## Heated blanket recall label (fresh pin 2) — `posts/2026-11-heated-blanket-recalls-2026/images/pin-2.png`

**Title**
Heated blanket recall 2026: where to find the model number before you plug it in

**Description**
Two 2026 CPSC recalls cover about 373,000 heated blankets: about 178,000 OCTROT throws (July 30) and about 195,000 JKMAX blankets and pads (Sept 17), with over 1,100 reports of smoking, melting or sparking. The JKMAX model number is on the back of the white remote and on the packaging label; OCTROT's is on the packaging. If it matches, stop using it. The guide has paid Amazon links.

**Link**
https://acts39.blogspot.com/2026/11/heated-blanket-recalls-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=blanket-2

**Alt text**
Verdict Picks recall pin: about 373,000 heated blankets recalled in 2026 (OCTROT July 30, JKMAX September 17); the JKMAX model number is on the back of the white remote, OCTROT's on the packaging; CPSC notices.

**Board**
Recall Checks & Home Safety

**Release after**
2026-12-14

**Image spec**
title ["Heated blanket", "recall: check", "the label"] · pin ["About 373,000 recalled in 2026", "JKMAX: back of the white remote", "OCTROT: on the packaging"] · products ["sunbeam-luxe"]

---

## Heated blanket safety (fresh pin 3) — `posts/2026-11-heated-blanket-recalls-2026/images/pin-3.png`

**Title**
Heated throw safety: who shouldn't use one, and the auto-off to look for

**Description**
A heated throw is cheap to run (a 100 W throw is at most about 14.5 cents for 8 hours at 18.16¢/kWh, EIA August 2026), but skip it for infants, anyone immobile and anyone who can't feel heat. Look for a short auto-off (the Sunbeam Royal Luxe has 4 hours) and check the label against CPSC recalls. The guide has paid Amazon links. #heatedblanket #homesafety

**Link**
https://acts39.blogspot.com/2026/11/heated-blanket-recalls-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=blanket-3

**Alt text**
Verdict Picks safety pin: do not use heated throws for infants, immobile people or anyone who cannot feel heat; choose a short auto-off such as the Sunbeam Royal Luxe's 4 hours; a 100 watt throw costs at most about 14.5 cents for 8 hours.

**Board**
Recall Checks & Home Safety

**Release after**
2026-12-27

**Image spec**
title ["Heated throw", "safety"] · pin ["Not for infants or the immobile", "Short auto-off (Sunbeam: 4 h)", "100 W: under 15¢ for 8 hours"] · products ["sunbeam-luxe", "beautyrest-marselle"]

---

## Dreo heater recall check (fresh pin 2) — `posts/2026-10-dreo-space-heater/images/pin-2.png`

**Title**
Dreo space heater recall: check if yours is the DR-HSH015 (not the DR-HSH004)

**Description**
On Oct 29, 2026 the CPSC recalled the Dreo DR-HSH015, a black ceramic heater with a remote (about 338,800 US units, fire and burn hazard). The Dreo Atom One DR-HSH004 in our review is not named in it. Read the model on the label under your heater before you plug it in; if it says DR-HSH015, stop using it and follow the CPSC remedy. The guide has paid Amazon links.

**Link**
https://acts39.blogspot.com/2026/10/dreo-space-heater-review-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=dreo-2

**Alt text**
Verdict Picks recall pin: Dreo DR-HSH015 ceramic heater recalled October 29, 2026, about 338,800 units, fire and burn hazard; the Atom One DR-HSH004 is not in the recall; check the label under the heater.

**Board**
Recall Checks & Home Safety

**Release after**
2026-12-15

**Image spec**
title ["Dreo heater:", "check the label"] · pin ["DR-HSH015: recalled Oct 29, 2026", "DR-HSH004 Atom One: not named", "About 338,800 units (CPSC)"] · products ["dreo-heater"]

---

## Space heater safety rules (fresh pin 3) — `posts/2026-10-dreo-space-heater/images/pin-3.png`

**Title**
Space heater safety: straight into the wall, 3 feet clear, never a power strip

**Description**
The space heater habits that matter most, from the CPSC: plug it straight into a wall outlet, never an extension cord or power strip, and keep it at least three feet from drapes, furniture and bedding. A 1500 W heater covers about 150 to 200 square feet. Our Dreo review shows the running cost and where it was cheapest. The guide has paid Amazon links. #spaceheater #homesafety

**Link**
https://acts39.blogspot.com/2026/10/dreo-space-heater-review-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=dreo-3

**Alt text**
Verdict Picks safety pin: plug a space heater straight into the wall, never into an extension cord or power strip, and keep it three feet from drapes, furniture and bedding; CPSC advice.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-23

**Image spec**
title ["Space heater", "3 rules"] · pin ["Straight into the wall", "No extension cord or power strip", "3 feet clear (CPSC)"] · products ["dreo-heater"]

---

## SAD lamp distance (fresh pin 2) — `posts/2026-12-sad-lamp-10000-lux-distance/images/pin-2.png`

**Title**
Buying a SAD lamp? Ask "10,000 lux at how many inches?"

**Description**
"10,000 lux" on a light box means little without a distance. In our check of 40 lamp listings at Target, Best Buy and Walmart (Dec 4, 2026), only 6 said at what distance, and the median stated distance was 18 inches. Yale measured the Carex Day-Light Classic Plus at 10,000 lux at 13 inches. Our guide compares seven lamps. The guide has paid Amazon links. #SADlamp #winterblues

**Link**
https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=sad-2

**Alt text**
Verdict Picks pin: only 6 of 40 store listings for 10,000 lux SAD lamps said at what distance, December 4, 2026; Yale measured the Carex Day-Light Classic Plus at 10,000 lux at 13 inches.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-16

**Image spec**
title ["10,000 lux", "at how many", "inches?"] · pin ["6 of 40 listings say the distance", "Median stated: 18 inches", "Carex Classic Plus: 13 in (Yale)"] · products ["carex-classic-plus", "verilux-happylight-luxe"]

---

## How to use a SAD lamp (fresh pin 3) — `posts/2026-12-sad-lamp-10000-lux-distance/images/pin-3.png`

**Title**
How to use a SAD light box: mornings, 20 to 30 minutes, at the lamp's distance

**Description**
How to use a 10,000 lux light therapy lamp: in the morning, within about an hour of waking, for 20 to 30 minutes (Mayo Clinic, Cleveland Clinic; NIMH says 30 to 45), at the lamp's stated distance, with the light slightly above and to the side. Ask your doctor first if you have eye disease or bipolar disorder, or take light-sensitizing medicine. The guide has paid Amazon links. #SADlamp #lighttherapy

**Link**
https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=sad-3

**Alt text**
Verdict Picks how-to pin: use a SAD lamp in the morning within an hour of waking for 20 to 30 minutes at its stated distance, light above and to the side; Mayo Clinic, Cleveland Clinic and NIMH; ask a doctor first.

**Board**
Winter Home Comfort Tips

**Release after**
2026-12-26

**Image spec**
title ["How to use", "a SAD lamp"] · pin ["Mornings, first hour awake", "20–30 min (Mayo); 30–45 (NIMH)", "At the lamp's stated distance"] · products ["carex-classic-plus"]

---

## SAD lamp: three checks before you buy (fresh pin 4) — `posts/2026-12-sad-lamp-10000-lux-distance/images/pin-4.png`

**Title**
3 checks before you buy a light therapy lamp for winter blues

**Description**
Three checks before buying a SAD lamp: ask a doctor first if you have bipolar disorder or eye disease, or take light-sensitizing drugs (Mayo Clinic, NIMH); make sure the box says 10,000 lux at a distance you can sit at; and buy where returns outlast four weeks. Yale says four weeks should tell you whether it works; Target, Walmart and Kohl's give 90 days for most items, Best Buy 15. The guide has paid Amazon links.

**Link**
https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=sad-4

**Alt text**
Verdict Picks checklist pin: before buying a light therapy lamp, ask a doctor, check 10,000 lux at a stated distance, and buy where returns last longer than four weeks, such as 90 days at Target, Walmart and Kohl's.

**Board**
Winter Home Comfort Tips

**Release after**
2027-01-02

**Image spec**
title ["SAD lamp:", "3 checks"] · pin ["Doctor first (Mayo, NIMH)", "10,000 lux at a stated distance", "Returns longer than 4 weeks"] · products ["carex-classic-plus", "carex-sky"]

---

## Heated throw running cost (fresh pin 2) — `posts/2026-10-bedsure-heated-blanket-throw/images/pin-2.png`

**Title**
How much does a heated throw cost to run? About a cent or two an hour

**Description**
A heated throw costs about a cent or two an hour to run; a 1500 W space heater is about 27 cents an hour at the 2026 average rate (our arithmetic, EIA-based). For a cozy night on the sofa, warm one person, not the room. Before first use, check the label: Bedsure model BS-HB5060 was in a March 2023 CPSC recall. The guide has paid Amazon links. #heatedthrow #cozynightin

**Link**
https://acts39.blogspot.com/2026/10/bedsure-heated-throw-review-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=throw-2

**Alt text**
Verdict Picks pin: a heated throw costs about a cent or two an hour against about 27 cents an hour for a 1500 watt space heater; check the label, since Bedsure model BS-HB5060 was recalled in March 2023.

**Board**
Winter Home Comfort Tips

**Release after**
2027-01-05

**Image spec**
title ["A cent or two", "an hour"] · pin ["Heated throw: about 1–2¢ an hour", "1500 W heater: about 27¢ an hour", "Check the label: 2023 recall"] · products ["bedsure-throw"]

---

## Heated throw auto-off (fresh pin 3) — `posts/2026-10-bedsure-heated-blanket-throw/images/pin-3.png`

**Title**
Buying a heated throw as a gift? Check the auto-off: 3 hours or 8 hours

**Description**
Heated throw listings that look alike differ: the same 50×60 throw is sold with a 3-hour or an 8-hour auto-off, and reviews on one listing may not describe another. Order the 8-hour Preheat version, and compare the model number with the 2023 CPSC recall list. Heated throws ran about $20 to $80 at major retailers in October 2026. The guide has paid Amazon links. #giftideas #heatedthrow

**Link**
https://acts39.blogspot.com/2026/10/bedsure-heated-throw-review-2026.html?utm_source=pinterest&utm_medium=pin&utm_content=throw-3

**Alt text**
Verdict Picks pin: heated throw listings vary between 3-hour and 8-hour auto-off; order the 8-hour Preheat version and check the model number against the 2023 CPSC recall.

**Board**
Winter Home Comfort Tips

**Release after**
2027-01-12

**Image spec**
title ["3 hours or", "8 hours?"] · pin ["Same throw, two auto-off versions", "Order the 8-hour Preheat one", "Check the 2023 recall list"] · products ["bedsure-throw"]

---

*Pre-paste checks for the session:*
1. Every title is 100 characters or fewer and every description 500 or fewer (the session must re-count after any edit).
2. Every price names a store and date.
3. No Amazon prices, ratings or review counts.
4. "The guide has paid Amazon links." ends every description.
5. Every `pin-N.png` exists on Pages before its release date. `quick_pins.py:119` writes `length="0"` for a missing file, and Pinterest would get a broken image.

---

## 4. What is good and should stay

* **The facts in both Reddit drafts are right after the owner's corrections** (`reddit-drafts-2026-12.md:3-6`): the disposal advice is the right way round, the unsupported claims are gone, and there is no Amazon link anywhere. Only the venue, the format and the link need changing.
* **The fixed pin pattern works on Pinterest:** a number-first title, a description that opens with the search phrase, a 2:3 pin with a dated source line, and alt text that states the claim (`pins-2026-12.md:9-19`).
* **The feed's built-in restraint** (3 a day, newest first, ended sales held back; `quick_pins.py:15-16, :26`) is the right shape for Pinterest's spam signals. Keep it as fresh pins are added.
* **Owner choice for API pins** (`scripts/pinterest_pins.py` docstring, `**Approved**`) matches Pinterest's Developer Guidelines. Claude never adds `Approved`. Keep that.
* **Recall-first winter content** (hand warmers, heated blankets, the Dreo label check) is the most saveable and shareable material on the site, on both platforms, because it answers "is mine safe?" before "what should I buy?".

## Sources (read or searched 2026-12-05)
* Pinterest Help, auto-publish Pins from your RSS feed: https://help.pinterest.com/en/business/article/auto-publish-pins-from-your-rss-feed
* Pinterest Business, 2026 brand moments playbook: https://business.pinterest.com/blog/pinterest-brand-moments-guide-2026/
* Pinterest Business, building an audience in 2025 ("add more content every week"): https://business.pinterest.com/en-gb/blog/how-to-build-audience-pinterest/
* Tailwind (vendor), fresh-pin definition, 2025: https://www.tailwindapp.com/blog/fresh-pin-definition-2025
* Search-result copies of the r/Frugal rules and wiki: https://nyc1.lr.ggtyler.dev/r/Frugal/wiki/rules , https://r.datuan.dev/r/Frugal/wiki/index (mirrors; not opened)
* r/YouShouldKnow Rule 2 mod announcement (Aug 25, 2020), mirrored: https://lr.eu.psf.lt/r/YouShouldKnow/comments/igb8ws/ysk_we_will_be_more_strongly_enforcing_rule_2 (mirror; not opened)
* r/BuyItForLife rule copies: https://axebps-redlib.hf.space/r/BuyItForLife/wiki/3rdparty , https://thehiveindex.com/communities/r-buy-it-for-life/
* r/homeautomation wiki rules copy: https://axebps-redlib.hf.space/r/homeautomation/wiki/rules
* Thread Otter rule summaries (third party, Sept–Oct 2026): https://www.threadotter.com/subreddit-rules/homeimprovement , /frugal , /youshouldknow , /buyitforlife , /smarthome
* Hive Index, r/HomeImprovement: https://thehiveindex.com/communities/r-homeimprovement/
* Reddit self-promotion guidance, secondhand: https://redship.io/blog/reddit-self-promotion-rules-2026 , https://gleam.io/faq/marketing-and-growth-strategies/promotion/reddit-90-10-rule-explained
