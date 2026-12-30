#!/usr/bin/env python3
"""Turn a post's comic (webtoon.json + toon-art/) into a YouTube Short: 1080x1920, 30 fps, under 60 s, music, English
subtitles, plus subtitle files and titles/descriptions in 11 languages (translated by Gemini through the proxy-held key).

  python3 scripts/toon_shorts.py posts/<dir> OUT_DIR [--no-translate]

Writes OUT_DIR/<id>.mp4, <id>.<lang>.srt for every language and <id>-youtube.json (title and description per language,
plus the upload settings). Layout v2 (2026-12-06, from the channel's retention data: viewers left between 4 and 12 s while
the panel filled a third of the screen and the lines were small bubble text): every story panel is its clean art at the
full 1080 width (tall art fills the screen) with a stronger push-in, the spoken line is burned in as big captions of three or
four words, no title band on top; a fact card (a panel without art) is its lettered panel at the full width. SHORTS_LAYOUT=v1
gives the old layout. Music is synthesised by scripts/make_music.py (no samples).
Needs FFMPEG (scripts/bootstrap.sh) and Playwright (scripts/render_png.mjs).
"""
import json, os, pathlib, re, subprocess, sys, urllib.request, urllib.error, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import webtoon
import subscribe_cue as SC

ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = os.environ.get("FFMPEG") or str(next(pathlib.Path("/tmp").glob("claude-0/*/*/scratchpad/ffm/node_modules/ffmpeg-static/ffmpeg"), "ffmpeg"))
VW, VH, FPS, XF = 1080, 1920, 30, 0.35
LANGS = {"en": "English", "es": "Spanish", "pt": "Portuguese (Brazil)", "fr": "French", "de": "German", "ja": "Japanese",
         "ko": "Korean", "zh-Hans": "Chinese (Simplified)", "hi": "Hindi", "id": "Indonesian", "vi": "Vietnamese"}
BLOG = "https://acts39.blogspot.com"

def run(*a): subprocess.run([str(x) for x in a], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def panel_lines(p):
    out = []
    for it in p.get("items", []) + p.get("over", []):
        if it["t"] in ("say", "narr"): out.append(it["text"])
        elif it["t"] == "card": out.append(it["title"] + ": " + "; ".join(" ".join(r[:2]) if isinstance(r, list) else r for r in it["rows"]))
        elif it["t"] == "text": out.append(it["text"])
    return out

def band_svg(top, bottom):
    def t(x, y, s, size, weight, fill, anchor="middle", ls=0):
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter,Helvetica,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}">{html.escape(s)}</text>'
    lines = webtoon.wrap(top[1], 960, 46, True)[:2]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW} {VH}">'
            f'<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1424" stop-opacity="0.92"/><stop offset="1" stop-color="#0B1424" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="g2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0B1424" stop-opacity="0.92"/><stop offset="1" stop-color="#0B1424" stop-opacity="0"/></linearGradient></defs>'
            f'<rect width="{VW}" height="300" fill="url(#g1)"/><rect y="{VH-260}" width="{VW}" height="260" fill="url(#g2)"/>'
            + t(VW / 2, 92, top[0], 30, 800, "#7FD1A8", ls=6)
            + "".join(t(VW / 2, 158 + i * 56, l, 46, 800, "#FFFFFF") for i, l in enumerate(lines))
            + t(VW / 2, VH - 120, bottom, 34, 700, "#FFFFFF")
            + t(VW / 2, VH - 72, "Characters are fictional · art made with Google Gemini (AI)", 24, 500, "#C9D4E5")
            + '</svg>')

def gemini_json(prompt, model="gemini-3.1-pro-preview"):
    """Native Gemini API (x-goog-api-key) first, the OpenAI-compatible endpoint (Bearer) if that key is not set up."""
    try:
        body = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseMimeType": "application/json"}}).encode()
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body,
                                     headers={"x-goog-api-key": "proxy-injected", "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=600))
        txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
    except urllib.error.HTTPError as e:
        if e.code not in (400, 401, 403): raise
        body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}], "response_format": {"type": "json_object"}}).encode()
        req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", data=body,
                                     headers={"Authorization": "Bearer proxy-injected", "Content-Type": "application/json"})
        txt = json.load(urllib.request.urlopen(req, timeout=600))["choices"][0]["message"]["content"]
    return json.loads(re.sub(r"^```(json)?|```$", "", txt.strip(), flags=re.M))

def srt_time(t):
    ms = int(round(t * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

def panel_speakers(p):
    sp = {"narrator"}
    for it in p.get("items", []) + p.get("over", []):
        if it["t"] == "say": sp.add(it.get("who", "narrator"))
    return sorted(sp)

def still(png, D, out, W=None, H=None, zoom=0.05):
    W, H = W or VW, H or VH
    run(FF, "-y", "-framerate", "30", "-loop", "1", "-t", f"{D:.3f}", "-i", png, "-filter_complex",
        f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='1+{zoom}*on/({D*30:.0f})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,format=yuv420p[v]",
        "-map", "[v]", "-t", f"{D:.3f}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", out)

def panel_clip(png, art, D, band, out):
    w, h = [int(v) for v in subprocess.run(["identify", "-format", "%w %h", str(png)], capture_output=True, text=True).stdout.split()]
    fw = 1000; fh = round(fw * h / w)
    if fh > 1340: fh = 1340; fw = round(fh * w / h)
    src = art if art is not None and art.exists() else png
    flt = (f"[0:v]scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH},gblur=sigma=28,eq=brightness=-0.18:saturation=1.1[bg];"
           f"[1:v]scale={fw}:{fh},format=rgba,scale=w='trunc({fw}*(1+0.05*t/{D:.3f})/2)*2':h=-2:eval=frame[fg];"
           f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2+30':eval=frame[v1];[2:v]format=rgba,scale={VW}:{VH}[band];[v1][band]overlay=0:0,fps={FPS},format=yuv420p[v]")
    run(FF, "-y", "-loop", "1", "-t", f"{D:.3f}", "-i", src, "-loop", "1", "-t", f"{D:.3f}", "-i", png, "-loop", "1", "-t", f"{D:.3f}", "-i", band,
        "-filter_complex", flt, "-map", "[v]", "-r", FPS, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out)

LAYOUT = os.environ.get("SHORTS_LAYOUT", "v2")
# First-five-seconds hook type (daily/toon-episodes.md, "구 방식 대 새 방식 비교"): the 2026-12-13 comparison kept the v2 layout
# and changed only the hook; the owner chose the trap hook for the next four Shorts (2026-12-14, ep24-ep27). youtube.json
# "hook_type" overrides it for one Short. When the trap test is decided, set the winner here.
HOOK_TYPE = "trap"
HOOK_RULES = {
    "trap": "HOOK TYPE: TRAP. The first line names the mistake or trap buyers fall into, as a surprising warning in plain words "
            "('Your dog can back right out of a harness sized by weight!', 'Tastes like a basement? The mold lives in a ring nobody removes!'), "
            "not a price and not praise; the story then shows the trap happening and the fix.",
    "saving": "HOOK TYPE: SAVING. The first line is the biggest saving or value surprise, with its source.",
    "spec": "HOOK TYPE: SPEC. The first line is the most striking spec and what it means in daily life.",
    "praise": "HOOK TYPE: PRAISE. The first line is how strongly owners rate it, naming the non-Amazon source.",
}

def panel_clip_v2(png, art, D, out):
    """Clean art at the full width over its blurred copy (tall art fills the frame), push-in 9%; a card panel (no art)
    is the lettered panel at the full width. The upper part stays clear of the Shorts title and the lower 30% is left for
    the captions and the Shorts controls."""
    src = art if art is not None and art.exists() else png
    w, h = [int(v) for v in subprocess.run(["identify", "-format", "%w %h", str(src)], capture_output=True, text=True).stdout.split()]
    if src is png:
        fw = VW; fh = round(fw * h / w)
        if fh > 1300: fh = 1300; fw = round(fh * w / h)
        y = f"(H-h)/2-170"
    elif h / w >= 1.3:                                   # tall art: fill the frame
        fh = VH; fw = round(fh * w / h)
        if fw < VW: fw = VW; fh = round(fw * h / w)
        y = "(H-h)/2"
    else:                                                # square or wide art: full width, a little above the middle
        fw = round(VW * 1.06); fh = round(fw * h / w); y = f"(H-h)/2-200"
    flt = (f"[0:v]scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH},gblur=sigma=30,eq=brightness=-0.28:saturation=1.15[bg];"
           f"[1:v]scale={fw}:{fh},format=rgba,scale=w='trunc({fw}*(1+0.09*t/{D:.3f})/2)*2':h=-2:eval=frame[fg];"
           f"[bg][fg]overlay=x='(W-w)/2':y='{y}':eval=frame,fps={FPS},format=yuv420p[v]")
    run(FF, "-y", "-loop", "1", "-t", f"{D:.3f}", "-i", src, "-loop", "1", "-t", f"{D:.3f}", "-i", src,
        "-filter_complex", flt, "-map", "[v]", "-r", FPS, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out)

def motion_clip(mp4, D, out, W=None, H=None, over=None, card=False):
    """A moving panel (toon_motion.py) cut or slowed to D seconds. over: a transparent PNG laid on top (cover lettering,
    captions, band). card=True shows a portrait clip as a card over its own blurred copy (story panels in the long-form).
    The first 0.3 s is dropped: the model still settles from the source picture there."""
    W, H = W or VW, H or VH
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", subprocess.run([str(FF), "-i", str(mp4)], capture_output=True, text=True).stderr)
    have = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) - 0.3
    slow = min(1.6, max(1.0, (D + 0.1) / have))            # slower rather than frozen; past 1.6x the last frame holds
    base = f"[0:v]trim=start=0.3,setpts={slow:.4f}*(PTS-STARTPTS),tpad=stop_mode=clone:stop_duration={D:.2f},fps={FPS}"
    if card: flt = (base + f",split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,eq=brightness=-0.2:saturation=1.1[bg];"
                    f"[b]scale=-2:{round(H * 0.8 / 2) * 2}[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2+8[m]")
    else: flt = base + f",scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}[m]"
    ins = ["-i", mp4]
    if over: ins += ["-loop", "1", "-i", over]; flt += f";[1:v]format=rgba,scale={W}:{H}[o];[m][o]overlay=0:0,format=yuv420p[v]"
    else: flt += ";[m]format=yuv420p[v]"
    run(FF, "-y", *ins, "-filter_complex", flt, "-map", "[v]", "-an", "-t", f"{D:.3f}", "-r", FPS, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out)

def captions_ass(cues, whos, path, skip_until=0.0):
    """Big burned-in captions: each spoken line in chunks of up to four words (22 characters), timed by length.
    Narrator white, characters yellow. Lines spoken before skip_until (the hook over the cover, whose words are on it) are left out."""
    def ts(t): t = max(0, t); return f"{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}"
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
            "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: N,Inter Display,84,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,140,560,1\n"
            "Style: C,Inter Display,84,&H003FD2FF,&H003FD2FF,&H00101010,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,140,560,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = []
    for (a, b, text), who in zip(cues, whos):
        if b <= skip_until: continue
        words = text.split(); chunks, cur = [], []
        for wd in words:
            if cur and (len(cur) >= 4 or len(" ".join(cur + [wd])) > 22): chunks.append(cur); cur = []
            cur.append(wd)
        if cur: chunks.append(cur)
        total = sum(len(" ".join(c)) + 2 for c in chunks); t = a
        for c in chunks:
            d = (b - a) * (len(" ".join(c)) + 2) / total
            ev.append(f"Dialogue: 0,{ts(t)},{ts(t + d)},{'N' if who == 'narrator' else 'C'},,0,0,0,,{{\\fad(40,0)}}" + " ".join(c).upper().replace("{", "(").replace("}", ")"))
            t += d
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")

def localize(sid, out, title, description, tags, lines, kind):
    """Title, description, tags and the spoken subtitle lines in the 11 languages (cached per input)."""
    import hashlib
    cache_f = out / f"{sid}-i18n-cache.json"; key = hashlib.sha1(json.dumps([title, description, tags, lines]).encode()).hexdigest()
    cache = json.loads(cache_f.read_text(encoding="utf-8")) if cache_f.exists() else {}
    if cache.get("key") != key: cache = {"key": key, "meta": {}, "subs": {}}
    cache["meta"]["en"] = {"title": title, "description": description, "tags": tags}; cache["subs"]["en"] = lines
    for lang, name in LANGS.items():
        if lang in cache["meta"]: continue
        ask = (f"Translate this YouTube {kind}'s title, description, tags and spoken subtitle lines from English into {name}, natural and lively as a native "
                        f"speaker would write them, keeping the jokes. Keep product names, model numbers, prices, URLs, hashtags, chapter timestamps and source names "
                        f"exactly; translate dates naturally; 'space heater' is an electric room heater. Tags: 10 to 15 short search terms people in that language "
                        f"really type (keep brand names). Return JSON {{\"title\": str (max 100 characters), \"description\": str, \"tags\": [str], "
                        f"\"subtitles\": [str] (same count and order)}}.\n\n" + json.dumps({"title": title, "description": description, "tags": tags, "subtitles": lines}, ensure_ascii=False))
        for attempt in range(3):     # the model sometimes wraps the object in a list or drops a line: ask again
            r = gemini_json(ask); r = r[0] if isinstance(r, list) and len(r) == 1 else r
            if isinstance(r, dict) and len(r.get("subtitles", [])) == len(lines): break
        else: raise SystemExit(f"{lang}: subtitle count mismatch")
        cache["meta"][lang] = {"title": r["title"][:100], "description": r["description"], "tags": r["tags"]}; cache["subs"][lang] = r["subtitles"]
        cache_f.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8"); print("translated", lang)
    return cache["meta"], cache["subs"]

def main(d, out, translate=True):
    import toon_voice as V
    d = pathlib.Path(d); out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    spec, blocks = webtoon.build(d, return_blocks=True); sid = spec["id"]
    yt = json.loads((d / "youtube.json").read_text(encoding="utf-8"))
    work = out / f"{sid}-work"; png = work / "png"; png.mkdir(parents=True, exist_ok=True)
    for f in list(png.glob("*")) + list(work.glob("c*.mp4")): f.unlink()
    for i, (gap, h, svg, tr) in enumerate(blocks):
        (png / f"b{i:02d}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}"><rect width="800" height="{h}" fill="#fff"/>{svg}</svg>', encoding="utf-8")
    (png / "band.svg").write_text(band_svg((f'VERDICT PICKS TOON · EP {sid[2:]}', spec["title"]), yt.get("band", "Full review & today's price: acts39.blogspot.com")), encoding="utf-8")
    subprocess.run(["node", str(ROOT / "scripts" / "render_png.mjs"), str(png)], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["node", str(ROOT / "scripts" / "render_png.mjs"), str(png), "band.svg"], check=True, stdout=subprocess.DEVNULL, env={**os.environ, "ALPHA": "1"})
    cover = ROOT / "shorts" / "thumbs" / f"{sid}-cover.jpg"
    # shots: the cover (or the title card), every panel, the end card
    shots = [("still", cover if cover.exists() else png / "b00.png", None)]
    # youtube.json "short_panels": the panel numbers (1-based) the Short uses, 7 to 9 picked from the comic (plan v2,
    # daily/toon-episodes.md); without it every panel is used
    pick = [i for i in range(1, len(blocks) - 1) if i in yt.get("short_panels", range(1, len(blocks) - 1))]
    shots += [("panel", png / f"b{i:02d}.png", d / "toon-art" / f"{sid}-p{i:02d}.jpg") for i in pick]
    shots.append(("panel", png / f"b{len(blocks)-1:02d}.png", None))
    # youtube.json "hook": the single biggest point, said in the first five seconds; "short_facts": sourced owner praise, the
    # lowest price and differences the voice-over may use (content rules, daily/toon-episodes.md, 2026-12-06)
    plan = ([{"kind": "hook over the cover: say the HOOK here" if yt.get("hook") else "hook over the cover",
              "text": ([yt["hook"]] if yt.get("hook") else []) + [spec["title"], spec.get("subtitle", "")] + yt["thumb"]["lines"], "speakers": ["narrator"]}]
            + [{"kind": "panel", "text": panel_lines(spec["panels"][i - 1]), "speakers": panel_speakers(spec["panels"][i - 1])} for i in pick]
            + [{"kind": "end card", "text": [spec.get("end", ""), "The full review, today's price and the sources are on Verdict Picks. End with the owner's call to action (2026-12-05): 'See the full table and our pick on Verdict Picks: tap Prof H Lab, then the Verdict Picks link.' For a recall or safety story instead: 'Flip yours over and check the number on the bottom: the full recall list is in Recall Check on Verdict Picks; tap Prof H Lab to get there.' Never say the link is in the description (Shorts links are not clickable). Add one short share line for the person this story is about, e.g. 'Send this to whoever buys Grandma's gifts.' (plan v2: the Shorts had no shares)."], "speakers": ["narrator", "vera"]}])
    script = V.write_script(plan, f"YouTube Short (about 25 to 40 seconds) of the comic '{spec['title']}'. Retention rules from the channel data (2026-12-06): "
                           f"the first line starts in the middle of the problem (no scene-setting such as 'Saturday at the park' or 'Thanksgiving night' in the "
                           f"first three shots; a scene-setting panel gets no line or three words at most); every line is short enough to read as captions; "
                           f"the last line lands back on the opening question so the loop replays naturally. Shot 0 is the hook (owner-approved rule, 2026-12-12): exactly ONE line, "
                           f"at most 9 words, said by the narrator to the viewer ('your', 'you') or as a direct question, naming the trap or the most surprising number in the shot texts; "
                           f"never introduce a character and never read the title", d / "narration-short.json", yt.get("words", 80), facts=yt.get("short_facts", []),
                            extra=HOOK_RULES[yt.get("hook_type", HOOK_TYPE)])
    # time every shot to its voice lines
    voiced, dur = [], []
    for k, lines in enumerate(script):
        vs = [(l, *V.synth(l["text"], l["who"])) for l in lines]
        speech = sum(x[2] for x in vs) + 0.12 * max(0, len(vs) - 1)
        board = 0 < k < len(script) - 1 and "art" not in spec["panels"][pick[k - 1] - 1]
        dur.append(max(3.6 if board else 1.8, speech + 0.75)); voiced.append(vs)
    starts, x = [], 0.0
    for D in dur: starts.append(x); x += D - XF
    total = x + XF
    clips, moving = [], 0
    for k, ((kind, p, art), D) in enumerate(zip(shots, dur)):
        c = work / f"c{k:02d}.mp4"
        # moving panels (owner request, 2026-12-30; scripts/toon_motion.py): a panel without a clip keeps the still picture
        mv = d / "toon-motion" / (f"{sid}-cover.mp4" if kind == "still" else f"{art.stem}.mp4" if art else "none")
        if mv.exists():
            over = None
            if kind == "still":
                import toon_thumbs as TT
                over = work / "lettering.png"; TT.letter(None, yt["thumb"], VW, VH, over)
            motion_clip(mv, D, c, over=over); moving += 1
        elif kind == "still": still(p, D, c)
        elif LAYOUT == "v2": panel_clip_v2(p, art, D, c)
        else: panel_clip(p, art, D, png / "band.png", c)
        clips.append(c)
    placed, cues, whos = [], [], []
    for k, vs in enumerate(voiced):
        t = starts[k] + (0.25 if k else 0.15)
        for l, f, sec in vs: placed.append((t, f)); cues.append((t, t + sec, l["text"])); whos.append(l["who"]); t += sec + 0.12
    music = work / "music.wav"; mixed = work / "mix.wav"
    subprocess.run([sys.executable, str(ROOT / "scripts" / "make_music.py"), str(music), str(int(total) + 2), str(yt.get("music_seed", 7))], check=True, stdout=subprocess.DEVNULL)
    V.mix(placed, total, music, mixed)
    ins = []; [ins.extend(["-i", str(c)]) for c in clips]
    chain, last, off = [], "[0:v]", 0.0
    for i in range(1, len(clips)):
        off += dur[i - 1] - XF; chain.append(f"{last}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}]"); last = f"[x{i}]"
    mp4 = out / f"{sid}.mp4"
    if LAYOUT == "v2":
        captions_ass(cues, whos, work / "cap.ass")
        chain.append(f"{last}subtitles={work / 'cap.ass'}[cap]"); last = "[cap]"
    if not chain: chain.append(f"{last}null[only]"); last = "[only]"
    run(FF, "-y", *ins, "-i", mixed, "-filter_complex", ";".join(chain), "-map", last, "-map", f"{len(clips)}:a", "-t", f"{total:.2f}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", work / "nocue.mp4")
    SC.burn(work / "nocue.mp4", mp4, y=SC.TOON_Y, size=(VW, VH), total=total, ff=FF,
            enc=["-c:v", "libx264", "-preset", "slow", "-crf", "21", "-maxrate", "8M", "-bufsize", "12M", "-pix_fmt", "yuv420p"])
    meta, subs = localize(sid, out, yt["title"], yt["description"], yt.get("tags", []), [c[2] for c in cues], "Short") if translate else ({"en": {"title": yt["title"], "description": yt["description"], "tags": yt.get("tags", [])}}, {"en": [c[2] for c in cues]})
    for lang, lines in subs.items():
        (out / f"{sid}.{lang}.srt").write_text("".join(f"{k+1}\n{srt_time(a)} --> {srt_time(b)}\n{line}\n\n" for k, ((a, b, _), line) in enumerate(zip(cues, lines))), encoding="utf-8")
    if cover.exists(): subprocess.run(["convert", str(cover), "-quality", "90", str(out / f"{sid}-thumb.jpg")], check=True)
    (out / f"{sid}-youtube.json").write_text(json.dumps({"video": mp4.name, "thumbnail": f"{sid}-thumb.jpg", "orientation": "1080x1920", "seconds": round(total, 1),
        "default_language": "en", "made_for_kids": False, "category": "Howto & Style", "altered_content": "No (stylised cartoon, not realistic)",
        "paid_promotion": False, "voices": "Google Gemini TTS (AI voices)", "hook_type": yt.get("hook_type", HOOK_TYPE), "languages": LANGS, "metadata": meta}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    import shutil; shutil.rmtree(work, ignore_errors=True)
    print(f"{mp4} ({mp4.stat().st_size // 1024} KB, {total:.1f} s, {len(clips)} shots, {moving} moving, {len(cues)} voice lines); subtitles: {', '.join(subs)}")

if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], "--no-translate" not in a)
