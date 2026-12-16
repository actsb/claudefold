# Review 09: 21 travel Shorts and 2 long-forms

Checked December 16, 2026. Specs, `meta.json`, dossiers, posts and reviews 03 to 08 read in full. Frames taken at 1 per second from all 21 Shorts (S2, S7 in the new render; S13 pictures from the old render, words from the spec).
The long-forms were still rendering: judged from the spec, the photos and clip segments they use, `info.json` timings and the two thumbnails. I could not listen to the audio.
**Result: 1 BLOCKER, 13 MAJOR, 22 MINOR.** After a title change, run `--translate` again for that video (11 languages).

| Video | Quote or second | Problem | Exact replacement | Severity |
|---|---|---|---|---|
| long1 | 0:09 to 0:18.9, clip v7 `"at": 1` | The shot lasts 9.4 s, so it runs to 10.4 s of the clip. From 10.3 s people enter the frame, unblurred, one in clear profile. The description says "faces are blurred" | `"clip": {"f": "v7", "at": 1, "slow": 1.15}` (ends at 9.2 s, clean; do not start earlier than 1, a person sits in frame). Keep v7 `"at": 2` at 1:48: it ends at about 9.9 s | BLOCKER |
| long1 | 1:37 "watched the roofs go from gray to pink", clip v0 `"at": 9` | v0 is a full-night clip with black sky. Picture says the opposite of the words | `"clip": {"f": "v5", "at": 1}` (the dusk clip of S3) | MAJOR |
| s09, long1 | s09 0:22 "It was worth the wait."; long1 "At the fish market you choose downstairs, and eat upstairs." (`batumi_003`) | That plate is an earlier lunch, on the coast north of Batumi (reviews 06, 08; post corrected). Here it is passed off as the market meal | s09: `"img": ["batumi_109@.5,.7", "batumi_100"]`. long1: `"img": ["batumi_109@.5,.3", "batumi_109@.5,.7"]` | MAJOR |
| s04, long1 | s04 0:13 "This is the view from Jvari Monastery"; long1 1:43 "Jvari Monastery, on a hill" (`mtskheta_047`) | The photo looks into the walled yard of Svetitskhoveli, in the town below, and shows a bride on her wedding day | s04: `["mtskheta_026", "mtskheta_005", "mtskheta_014"]`. long1: `["mtskheta_026", "mtskheta_005"]` | MAJOR |
| s03 | 0:26 to 0:30 "So when your guidebook says visit the fortress:" (`tbilisi_091`) | The gold-lit walls are the gate and belfry of Sameba Cathedral. Viewers will take them for Narikala | Split the shot: "Stay on the path, don't cross the fences, and wait for the lights." with `tbilisi_077` and clip v0 `"at": 2`; then "So when your guidebook says visit the fortress:" with `tbilisi_074` | MAJOR |
| s12 | "Nobody had mentioned a leather store." | No dossier or post supports it, and it accuses the tour company | "We were on a group bus tour of Turkey. The show was inside a leather store." | MAJOR |
| s12, long2 | Cards "Same morning" and "How the morning went" | Wrong: the dossier puts the Ephesus walk in the afternoon | s12: "Same day". long2: "How the day went" | MAJOR |
| long2 | "We walked downhill, from the upper gate, in one hour." | Our minute 0 is Curetes Street, not the gate (post corrected after review 08). The hour leaves out the walk from the gate | "We walked downhill, from the upper streets to the harbor end, in about an hour." | MAJOR |
| s08, long1 | Cards "What you pay" and "Prometheus Cave", source "nationalparks.ge, December 2026" | That page shows no prices (review 06); the post now names the real source | "Prices: agency list, read by The Georgian Guide, October 2026. Boat season: nationalparks.ge" | MAJOR |
| s08 | Title "Prometheus Cave Tickets, Boat and Winter Hours" | The video never gives the hours | Card row 3: `["Winter hours", "10 to 5"]` in place of `["Inside, all year", "57 F"]` (57 degrees is spoken later anyway) | MAJOR |
| s05 | Title "Georgian Qvevri Wine: Why the Jars Are Underground" | The video never says why | "Georgian Qvevri Wine: The Jars Under the Floor" | MAJOR |
| s14 | Title "Cappadocia Balloons in Winter: 8 Flying Days" | Eight is February 2026 alone; January had 9 and December is unknown. Review 07 fixed this in the post, not here | "Cappadocia Balloons: 8 Flying Days in February 2026" | MAJOR |
| s21 | "As a tour extra, it was listed at sixty-five dollars." | "It" is our boat, whose price we say we never knew. The figure is from Korean package lists | "On Korean package tours, a boat ride here was listed at sixty-five dollars. Full-day tours with a boat started at twenty-seven." | MAJOR |
| s20 | "But as tour extras, this one was two hundred eighty dollars. Cappadocia's was three forty-four." | Reads as the price of the balloons we saw, or the US price; only small print says Korea | "We didn't fly. On Korean package tours, a flight here was listed at two hundred eighty dollars. In Cappadocia, three forty-four." | MAJOR |
| s15, long2 | s15 0:03; long2 Hagia Sophia (`istanbul_205`) | Shows the prayer floor, with a man standing in front, hands clasped (face blurred). Sightseers cannot use that floor now | s15: `istanbul_011@.6,.4`. long2: `["istanbul_011", "istanbul_206"]` | MINOR |
| s15 | "A fourth museum usually tips it." | Stops being true on April 1, 2027; the Short stays up | Add to `facts`: "From April 1, 2027 the pass is €120, and four museums only break even." | MINOR |
| s13 | 0:11 (`antalya_021@.5,.5`) | Two police vans in the middle of the picture; plates too small to read, but no reason to show them | `antalya_005@.5,.5` | MINOR |
| s16 | "Topkapi is fifty-four dollars" over `istanbul_172` | The picture is Dolmabahçe | `"img": ["istanbul_033@.5,.5", "istanbul_161@.5,.5"]` | MINOR |
| s16 | Card "Our time inside the gates" | The 91 minutes include the line outside | "Our time at each palace" | MINOR |
| s16 | "And check the day before the ticket:" | Heard as "check on the day before" | "So check the weekday before you buy a ticket:" | MINOR |
| s07 | `uplistsikhe_035` tagged "Mtskheta, Georgia"; clip v22 tagged "Batumi, Georgia" | Wrong places (long1 calls v22 "Black Sea coast") | "Eastern Georgia" and "Black Sea coast, Georgia" | MINOR |
| s07 | Title "Georgia in Winter: Dry Tbilisi, Wet Batumi" | The title alone can mean the US state | "Georgia (the Country) in Winter: Dry Tbilisi, Wet Batumi" | MINOR |
| s01 | "health and accident cover"; "What the cover needs"; `facts` "The cover must be" | British; Americans say "coverage" | "health and accident coverage"; "What the policy needs"; "The coverage must be" | MINOR |
| s08, long1 | "spring, summer and autumn" | American: fall | "spring, summer and fall" | MINOR |
| s09 | "Cooked on the spot took twenty-five minutes." | Without the quotation marks the sentence has no subject when heard | "Cooked on the spot? That took twenty-five minutes." and, so the loop still works, end with "Just order before you're hungry." | MINOR |
| s11 | "A church was already up there." | The climbers found ruins | "Church ruins were already up there."; `facts`: "It took our bus 3 hours 30 minutes, and we stayed 25 minutes." | MINOR |
| s14 | "Another company won't fly, either." | Does not follow from the line before it | "When it says no, no company flies." | MINOR |
| s18 | "there was an eight-sided tomb" | What is left of it still stands on the street | "there's an eight-sided tomb" | MINOR |
| s20 | "three hundred miles apart" | True in a straight line; the road is longer | "about three hundred miles apart, as the crow flies" | MINOR |
| s10 | Card: "Cave, 41 min" | The green line runs through the label | `["Cave, 41 min", 1.6, 0.75, 40, -50]` | MINOR |
| s03, s05 | `about` "it is the best place to watch the sunset"; tag "oldest wine method" | Neither claim has a source | "it is a good place to watch the sunset"; delete the tag | MINOR |
| long1 | "Blue winter was gone. This side of the country gets about ninety-six inches"; "Ask three prices ... the weight"; "with long stretches and no railing at all" | Odd phrase; 96 inches is Batumi only; a weight is not a price; garbled | "The blue sky was gone. Batumi gets about ninety-six inches"; "Ask three things"; "with long stretches of no railing at all" | MINOR |
| long2 | "Tickets are priced in euros"; card "at $1.08 per euro" | Topkapi, Dolmabahçe and the cistern charge lira (post corrected); €133 at 1.08 is $144, not $143 | "These tickets are priced in euros"; "at about $1.075 per euro" | MINOR |
| long2 | Title "Turkey in 6 Winter Days by Coach: We Timed the Tour" | "Coach" reads as airline seats; the thumbnail and post say bus | "Turkey in 6 Winter Days by Bus: We Timed the Tour" | MINOR |
| long2 | "The ministry lists the museum as open." | The post says our visit was before the rockfall; the video shows the site without saying so | "We were there before that. The ministry lists the museum as open." | MINOR |
| all Georgia | "Uplistsikhe", "Mtskheta", "Jvari", "Katskhi" have no `tts` | Names a synthetic voice is likely to get wrong | Listen once; if wrong, `tts`: "Oop-lees-tsee-kheh", "Mts-kheh-tah", "Jvah-ree", "Kahts-khee" (also "Pah-mook-kah-leh") | MINOR |

## Clean
- **Privacy, Shorts:** no recognizable face, readable plate, trip date or year, ticket or name. Faces near the camera are blurred, as is the close car in S2. "04 25" on the S2 fruit sign is a price per kilo. No child is identifiable.
- **Numbers:** all other minutes, prices, percentages and sums match the dossiers and posts. No claim of flying, riding the cave boat, swimming, entering the Harem or naming the underground city.
- **Text:** no missing glyphs (ç, ü, ö, ë, €), no cut-off text once the cards settle. Titles are 26 to 60 characters, place first, not clickbait apart from the rows above.
- **Hooks and loops:** strong first lines in 20 of 21; best are S11, S13, S18, S19. Lengths of 26 to 33 s are right.

## YouTube policy
- **Synthetic voice:** said in every description, and `containsSyntheticMedia` is true. **Made for kids:** correctly false; nothing here is aimed at children.
- **Inauthentic content:** moderate risk, not a stop. First-hand timings, own pictures and different facts help. The ten Türkiye Shorts and long2 are stills only, with one layout, because the clips folder holds no Türkiye footage. If the owner has any, put one clip in each, S12, S19 and S21 first. Do not add AI motion.
