#!/usr/bin/env python3
"""The channel's animated SUBSCRIBE cue: a red pill with a bell that pops in, is tapped by a cursor and rings.

  python scripts/subscribe_cue.py IN.mp4 OUT.mp4 [--at 120,350] [--y 28]   # add it to a finished video
  python scripts/subscribe_cue.py --watermark OUT.png                      # the channel's branding watermark

Design (owner request, 2026-12-25, from a check of well-known channels): one colour used nowhere else on the screen, the word
SUBSCRIBE spelled out, shown after the video has delivered something, never in the first seconds.
  long-forms  top right, 5 s at 35% of the video and 5 s when the end screen starts (19 s before the end)
  Shorts      over the captions, the last 4 s; the arrow points down to the real Subscribe button of the Shorts player
The picture itself cannot be clicked. The clickable parts are the branding watermark (computers only) and the end screen.
Renderers call overlay(t, times, long) for RGBA frames or burn(src, dst) on the finished file.
"""
import functools, json, math, os, shutil, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

FF = os.environ.get("FFMPEG", "ffmpeg"); FPS = 30
RED, RED2, WHITE, INK = (224, 22, 43), (172, 12, 30), (255, 255, 255), (16, 16, 16)
FONTS = ["C:/Windows/Fonts/segoeuib.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
DUR = {True: 5.0, False: 4.0}
TOON_Y = 1365      # comic Shorts: their captions sit higher than those of the travel Shorts, so the cue goes under them

def font(s):
    for f in FONTS:
        if os.path.exists(f): return ImageFont.truetype(f, s)
    return ImageFont.load_default(s)

def ease_back(t): t = max(0., min(1., t)); c = 1.70158; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

def bell(sz, angle=0):
    k = 4; n = sz * k; im = Image.new("RGBA", (n, n)); d = ImageDraw.Draw(im); u = n / 24
    d.pieslice((5 * u, 3 * u, 19 * u, 17 * u), 180, 360, fill=WHITE); d.rectangle((5 * u, 10 * u, 19 * u, 16 * u), fill=WHITE)
    d.polygon([(5 * u, 15 * u), (19 * u, 15 * u), (21.5 * u, 19 * u), (2.5 * u, 19 * u)], fill=WHITE)
    d.ellipse((10.8 * u, 1.2 * u, 13.2 * u, 4 * u), fill=WHITE); d.pieslice((9 * u, 17 * u, 15 * u, 23 * u), 0, 180, fill=WHITE)
    return im.rotate(angle, resample=Image.BICUBIC, center=(12 * u, 3 * u)).resize((sz, sz), Image.LANCZOS)

def pill(h, press=0.0, angle=0.0):
    k = 2; H = h * k; f = font(int(H * .44)); w = int(f.getlength("SUBSCRIBE") + H * 1.62)
    im = Image.new("RGBA", (w, H)); d = ImageDraw.Draw(im); col = tuple(int(a + (b - a) * press) for a, b in zip(RED, RED2))
    d.rounded_rectangle((0, 0, w - 1, H - 1), H // 2, fill=col + (255,), outline=WHITE, width=max(4, H // 22))
    d.text((int(H * 1.15), H / 2), "SUBSCRIBE", font=f, fill=WHITE, anchor="lm"); b = bell(int(H * .58), angle)
    im.alpha_composite(b, (int(H * .42), int(H * .21))); return im.resize((w // k, h), Image.LANCZOS)

def cursor(s):
    k = 4; n = s * k; im = Image.new("RGBA", (n, n)); u = n / 24
    p = [(4, 1), (4, 19), (8.6, 14.8), (11.6, 21.8), (14.8, 20.4), (11.8, 13.6), (18, 13.2)]
    d = ImageDraw.Draw(im); pts = [(x * u, y * u) for x, y in p]; d.polygon(pts, fill=WHITE); d.line(pts + pts[:2], fill=INK, width=int(1.7 * u), joint="curve"); return im.resize((s, s), Image.LANCZOS)

@functools.lru_cache(maxsize=400)
def frame(i, long):
    """RGBA frame i of the cue; the pill sits in a box with room for the shadow, the cursor and (Shorts) the arrow."""
    t = i / FPS; D = DUR[long]; h = 92 if long else 124; press = max(0, 1 - abs(t - 1.75) / .16)
    ring = 14 * math.sin((t - 1.8) * 22) * math.exp(-(t - 1.8) * 1.9) if t > 1.8 else 0
    p = pill(h, press, ring); W, H = p.width + 80, h + (70 if long else 120); im = Image.new("RGBA", (W, H))
    s = max(.02, ease_back(t / .4)) * (1 - .06 * press)
    if long and t > D - .3: s *= max(.02, (D - t) / .3)
    pw, ph = max(2, int(p.width * s)), max(2, int(h * s)); q = p.resize((pw, ph), Image.LANCZOS); x, y = (W - pw) // 2, 24 + (h - ph) // 2
    sh = Image.new("RGBA", q.size, (0, 0, 0, 0)); sh.putalpha(q.getchannel("A").point(lambda v: v * 90 // 255)); im.alpha_composite(sh, (x, min(H - ph, y + 7))); im.alpha_composite(q, (x, y))
    if .9 < t < 2.7:      # the cursor comes in, taps at 1.75 s and leaves
        u = min(1, (t - .9) / .7); u = u * u * (3 - 2 * u); c = cursor(int(h * .72)); cx, cy = int(W * .70 + (1 - u) * 60), int(24 + h * .48 + (1 - u) * 40)
        a = min(1, (t - .9) / .2, (2.7 - t) / .25); c.putalpha(c.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(c, (min(cx, W - c.width), min(cy, H - c.height)))
    if not long and t > .5:
        d = ImageDraw.Draw(im); by = 24 + h + 14 + 8 * math.sin(t * 7); cx = 110
        d.polygon([(cx - 34, by), (cx + 34, by), (cx, by + 40)], fill=RED + (255,), outline=WHITE); d.line([(cx - 34, by), (cx + 34, by), (cx, by + 40), (cx - 34, by)], fill=WHITE, width=5, joint="curve")
    return im

def times(total, long):
    if long: return [total * .35, total - 19] if total >= 90 else []
    return [total - DUR[False]] if total >= 12 else []

def pos(long, y=None):
    """top left corner of the cue's box in a 1920x1080 or 1080x1920 frame"""
    w = frame(30, long).width; return (1920 - w - 20, 4 if y is None else y) if long else (30, 1150 if y is None else y)

def overlay(t, ts, long):
    for a in ts:
        if a <= t < a + DUR[long]: return frame(int((t - a) * FPS), long)
    return None

def burn(src, dst, ts=None, y=None, enc=("-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p"), size=None, total=None, ff=FF):
    """size and total: pass them where ffprobe is missing (the cloud); enc: the video settings of the final file"""
    r = None if size and total else json.loads(subprocess.run([os.environ.get("FFPROBE", "ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", str(src)], capture_output=True, text=True, check=True).stdout)
    w, h = size or (r["streams"][0]["width"], r["streams"][0]["height"]); long = w > h; total = total or float(r["format"]["duration"]); ts = times(total, long) if ts is None else ts; x, y = pos(long, y)
    if not ts: shutil.copyfile(src, dst); return ts
    with tempfile.TemporaryDirectory() as td:
        n = int(DUR[long] * FPS)
        for i in range(n): frame(i, long).save(f"{td}/{i:03d}.png")
        ins, ch, last = [], [], "0:v"
        for k, a in enumerate(ts):
            ins += ["-framerate", str(FPS), "-i", f"{td}/%03d.png"]
            ch.append(f"[{k+1}:v]setpts=PTS+{a:.3f}/TB[s{k}];[{last}][s{k}]overlay={x}:{y}:eof_action=pass[o{k}]"); last = f"o{k}"
        subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(src), *ins, "-filter_complex", ";".join(ch), "-map", f"[{last}]", "-map", "0:a?", *enc, "-c:a", "copy", "-movflags", "+faststart", str(dst)], check=True)
    return ts

def watermark(dst):
    """300x300: the PH mark on top, a red SUBSCRIBE bar under it (readable at the 50 to 100 px YouTube shows)"""
    k = 4; n = 300 * k; im = Image.new("RGBA", (n, n)); d = ImageDraw.Draw(im); c = (50 * k, 0, 250 * k, 200 * k)
    d.ellipse(c, fill=(20, 32, 27, 255), outline=(64, 192, 148, 255), width=9 * k); d.text((150 * k, 101 * k), "PH", font=font(98 * k), fill=WHITE, anchor="mm")
    d.rounded_rectangle((0, 200 * k, n - 1, 299 * k), 22 * k, fill=RED + (255,), outline=WHITE, width=5 * k); s = 60 * k
    while font(s).getlength("SUBSCRIBE") > 272 * k: s -= 4
    d.text((150 * k, 248 * k), "SUBSCRIBE", font=font(s), fill=WHITE, anchor="mm"); im.resize((300, 300), Image.LANCZOS).save(dst)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--watermark"]: watermark(a[1])
    elif len(a) >= 2:
        o = dict(zip(a[2::2], a[3::2])); print("cue at", burn(a[0], a[1], [float(v) for v in o["--at"].split(",")] if "--at" in o else None, int(o["--y"]) if "--y" in o else None))
    else: sys.exit(__doc__)
