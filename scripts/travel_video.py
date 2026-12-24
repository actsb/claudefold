#!/usr/bin/env python3
"""Render the travel Shorts (1080x1920) and long-forms (1920x1080) from a JSON spec, the owner's own photos and clips.

  python scripts/travel_video.py shorts/travel/<id>.json [--sheet] [--novoice]

The photos (blurred copies without EXIF) and clips live outside the repository: .local/travel/photos and the owner's originals
(read only). The finished video goes to .local/travel/video/<id>.mp4 with an English .srt next to it; neither is committed.

Spec: {"id", "format": "short"|"long", "place", "seed", "shots": [...]}. A shot:
  say    the narration of this shot (one Gemini speech call, cached)
  img    photo names such as "tbilisi_066" (split evenly over the shot); "name@x,y" moves the point of interest (0..1)
  clip   {"f": "v8", "at": 1.0} a clip from the CLIPS table
  big    large text at the top;  hl: words of it drawn in the accent colour
  card   {"kind": "bars"|"stat"|"list"|"route"|"days"|"title", ...} a drawn card over the blurred photo
  move   "in" | "out" | "left" | "right" | "up" | "down" (default: chosen by the photo's shape)
  (the animated SUBSCRIBE cue is added by scripts/subscribe_cue.py; spec "subscribe": [seconds] moves it, false leaves it out)
  place  the small location label from this shot on;  pad: silent seconds after the line;  chapter: chapter name (long-forms)
"""
import json, math, os, pathlib, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import toon_voice as V
import make_music
import subscribe_cue as SC

ROOT = pathlib.Path(__file__).resolve().parent.parent
PH = ROOT / ".local" / "travel" / "photos"; OUT = ROOT / ".local" / "travel" / "video"
SRC_F = ROOT / ".local" / "travel" / "clips-folder.txt"   # one line: the folder of the owner's original clips (read only)
FF = os.environ.get("FFMPEG", "ffmpeg"); FPS = 30
NAVY, GREEN, GOLD, WHITE, PAPER = (27, 42, 65), (30, 142, 90), (255, 206, 84), (255, 255, 255), (247, 245, 240)
V.VOICES["travel"] = ("Charon", "a warm, curious travel storyteller talking to one friend, natural and unhurried, quietly amused, with clear American English")

def clips():
    if not SRC_F.exists(): return {}
    fs = sorted(p for p in pathlib.Path(SRC_F.read_text(encoding="utf-8").strip()).rglob("*.mp4") if "(1)" not in p.name)
    return {f"v{i}": p for i, p in enumerate(fs)}

_F = {}
def font(size, kind="big"):
    k = (size, kind)
    if k not in _F:
        if kind == "big":
            f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", size); f.set_variation_by_axes([700, 100])
        else: f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf" if kind == "bold" else "C:/Windows/Fonts/segoeui.ttf", size)
        _F[k] = f
    return _F[k]

def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def pop(t): t = max(0., min(1., t)); return 1 - (1 - t) ** 3

def wrap(d, text, f, w):
    out = []
    for para in text.split("\n"):
        cur = ""
        for wd in para.split():
            t = (cur + " " + wd).strip()
            if cur and d.textlength(t, font=f) > w: out.append(cur); cur = wd
            else: cur = t
        out.append(cur)
    return out

class Canvas:
    def __init__(s, fmt):
        s.long = fmt == "long"; s.W, s.H = (1920, 1080) if s.long else (1080, 1920)
        s.card = (150, 120, 1770, 840) if s.long else (70, 330, 960, 1260)          # area for cards
        s.capy = 985 if s.long else 1395; s.capsize = 50 if s.long else 78
        g = np.zeros((s.H, 1), np.float32); y = np.linspace(0, 1, s.H)[:, None]
        g = np.clip((y - .62) / .38, 0, 1) * .62 + np.clip((.30 - y) / .30, 0, 1) * .42
        s.shade = (1 - g).astype(np.float32)[:, :, None]

def load(name):
    foc = None
    if "@" in name: name, xy = name.split("@"); foc = tuple(float(v) for v in xy.split(","))
    b = cv2.imdecode(np.fromfile(str(PH / f"{name}.jpg"), np.uint8), cv2.IMREAD_COLOR)
    if b is None: raise SystemExit(f"photo not found: {name}")
    return b, foc

def rects(shape, C, move, foc):
    """start and end crop (cx, cy, scale = source px per output px)"""
    h, w = shape[:2]; smax = min(w / C.W, h / C.H); ar = (w / h) / (C.W / C.H)
    fx, fy = foc or (.5, .5)
    if move is None: move = "right" if ar > 1.5 else ("up" if ar < .67 else "in")
    def clampc(cx, cy, s): return (min(max(cx, C.W * s / 2), w - C.W * s / 2), min(max(cy, C.H * s / 2), h - C.H * s / 2), s)
    if move in ("in", "out"):
        a, b = clampc(w * fx, h * fy, smax), clampc(w * fx, h * fy, smax * .86)
        return (a, b) if move == "in" else (b, a)
    s = smax * .97
    if move in ("left", "right"):
        span = min(w - C.W * s, C.W * s * .55); c = w * fx
        a, b = clampc(c - span / 2, h * fy, s), clampc(c + span / 2, h * fy, s)
        return (a, b) if move == "right" else (b, a)
    span = min(h - C.H * s, C.H * s * .45); c = h * fy
    a, b = clampc(w * fx, c + span / 2, s), clampc(w * fx, c - span / 2, s)
    return (a, b) if move == "up" else (b, a)

def crop(img, r, C):
    cx, cy, s = r
    M = np.array([[1 / s, 0, C.W / 2 - cx / s], [0, 1 / s, C.H / 2 - cy / s]], np.float32)
    return cv2.warpAffine(img, M, (C.W, C.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def prescale(img, C):   # avoid aliasing: shrink once so that the crop scale stays near 1
    s = min(img.shape[1] / C.W, img.shape[0] / C.H)
    if s > 1.3: img = cv2.resize(img, None, fx=1.22 / s, fy=1.22 / s, interpolation=cv2.INTER_AREA)
    return img

def blend(fr, ov, x, y, a=1.0):
    """ov: RGBA numpy (RGB order); fr: BGR"""
    h, w = ov.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(fr.shape[1], x + w), min(fr.shape[0], y + h)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]; al = (o[:, :, 3:4].astype(np.float32) / 255) * a
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = (reg * (1 - al) + o[:, :, 2::-1].astype(np.float32) * al).astype(np.uint8)

def cap_img(text, size):
    f = font(size, "big"); d = ImageDraw.Draw(Image.new("L", (8, 8))); b = d.textbbox((0, 0), text, font=f, stroke_width=size // 10)
    im = Image.new("RGBA", (b[2] - b[0] + 24, b[3] - b[1] + 24)); ImageDraw.Draw(im).text((12 - b[0], 12 - b[1]), text, font=f, fill=WHITE, stroke_width=size // 10, stroke_fill=(16, 16, 16))
    return np.array(im)

def big_img(text, C, hl=""):
    W = 1100 if C.long else 860; size = 84 if C.long else (112 if len(text) < 34 else 92); f = font(size)
    d = ImageDraw.Draw(Image.new("L", (8, 8))); lines = wrap(d, text, f, W - 70); lh = int(size * 1.22)
    im = Image.new("RGBA", (W + 20, lh * len(lines) + 30)); d = ImageDraw.Draw(im); hls = {h.strip(".,!?").lower() for h in hl.split()}
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=f); y = 10 + i * lh
        d.rounded_rectangle((8, y, w + 60, y + lh - 2), 14, fill=NAVY + (232,)); x = 32
        for wd in ln.split():
            d.text((x, y + lh / 2 - 2), wd, font=f, fill=GOLD if wd.strip(".,!?").lower() in hls else WHITE, anchor="lm"); x += d.textlength(wd + " ", font=f)
    return np.array(im)

def tag_img(text, C):
    f = font(30 if C.long else 36, "bold"); d = ImageDraw.Draw(Image.new("L", (8, 8))); w = int(d.textlength(text, font=f)); h = 52 if C.long else 60
    im = Image.new("RGBA", (w + 66, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w + 65, h - 1), h // 2, fill=GREEN + (235,))
    d.ellipse((18, h / 2 - 7, 32, h / 2 + 7), fill=WHITE); d.text((44, h / 2 - 2), text, font=f, fill=WHITE, anchor="lm"); return np.array(im)

# ---------- cards: drawn over the blurred photo, t = seconds since the card appeared ----------
def card(C, c, t):
    x0, y0, x1, y1 = C.card; w, h = x1 - x0, y1 - y0; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); k = c["kind"]; L = C.long
    if k == "title":
        f = font(120 if L else 124); lines = wrap(d, c["title"], f, w - 60); y = h / 2 - len(lines) * (70 if L else 74) - 20
        if c.get("kicker"): d.text((w / 2, y - 60), c["kicker"].upper(), font=font(44, "bold"), fill=GOLD, anchor="mm")
        for ln in lines: d.text((w / 2, y + 60), ln, font=f, fill=WHITE, anchor="mm"); y += 142
        if c.get("note"):
            for ln in wrap(d, c["note"], font(44, "bold"), w - 120): d.text((w / 2, y + 40), ln, font=font(44, "bold"), fill=WHITE, anchor="mm"); y += 58
        return np.array(im)
    pad = 54; rows = c.get("rows", []); top = 0
    if k in ("bars", "list", "days"):      # shrink the card to its content and centre it in the area
        tl = len(wrap(d, c["title"], font(58 if L else 62), w - 2 * pad)) if c.get("title") else 0
        sl = len(wrap(d, c["source"], font(26 if L else 27, "reg"), w - 2 * pad)) if c.get("source") else 0
        need = 2 * pad + tl * 72 + 16 + (34 * sl + 14 if sl else 0) + (len(rows) * (170 if k == "bars" else 150) if k != "days" else math.ceil(c["total"] / 7) * (w - 2 * pad) / 7)
        if need < h: top = int((h - need) * (.5 if L else .28)); h = int(need)
    full = im; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=PAPER + (246,)); y = pad - 6
    if c.get("title"):
        f = font(58 if L else 62)
        for ln in wrap(d, c["title"], f, w - 2 * pad): d.text((pad, y), ln, font=f, fill=NAVY); y += 72
        y += 16
    foot = 0
    if c.get("source"):
        fs = font(26 if L else 27, "reg"); ls = wrap(d, c["source"], fs, w - 2 * pad); foot = 34 * len(ls) + 14
        for i, ln in enumerate(ls): d.text((pad, h - pad + 10 - foot + 14 + i * 34), ln, font=fs, fill=(95, 95, 95))
    bot = h - pad - foot; n = max(1, len(rows))
    if k == "stat":
        a = pop(t / .5); big = c["big"]; s = 300 if L else 270
        while ImageDraw.Draw(im).textlength(big, font=font(s)) > w - 2 * pad: s -= 10
        cy = (y + bot) / 2 - (60 if c.get("note") else 0); d.text((w / 2, cy), big, font=font(int(s * (.8 + .2 * a))), fill=GREEN, anchor="mm")
        if c.get("note"):
            yy = cy + s * .55 + 20
            for ln in wrap(d, c["note"], font(50, "bold"), w - 2 * pad): d.text((w / 2, yy), ln, font=font(50, "bold"), fill=NAVY, anchor="mm"); yy += 64
    elif k == "bars":    # rows: [label, value, "shown", accent?]
        mx = max(r[1] for r in rows); rh = min((bot - y) / n, 170)
        for i, r in enumerate(rows):
            a = pop((t - .12 * i) / .6); yy = y + i * rh; f = font(40 if L else 42, "bold")
            d.text((pad, yy), r[0], font=f, fill=NAVY); bw = (w - 2 * pad - 30 - max(d.textlength(q[2], font=font(46)) for q in rows)) * r[1] / mx * a
            col = GREEN if len(r) > 3 and r[3] else (120, 140, 170); by = yy + 58; bh = min(52, rh - 78)
            d.rounded_rectangle((pad, by, pad + max(bw, 12), by + bh), 10, fill=col)
            if a > .5: d.text((pad + bw + 18, by + bh / 2), r[2], font=font(46), fill=NAVY, anchor="lm")
    elif k == "list":    # rows: [left, right, accent?]
        rh = min((bot - y) / n, 150)
        for i, r in enumerate(rows):
            a = pop((t - .25 * i) / .4)
            if a <= 0: continue
            yy = y + i * rh; dx = int((1 - a) * 60)
            if i: d.line((pad, yy, w - pad, yy), fill=(208, 208, 204), width=2)
            fl, fr = font(42 if L else 44, "bold"), font(54 if L else 58); rw = d.textlength(r[1], font=fr); ls = wrap(d, r[0], fl, w - 2 * pad - rw - 24)[:2]
            for j, ln in enumerate(ls): d.text((pad + dx, yy + rh / 2 + (j - (len(ls) - 1) / 2) * 50), ln, font=fl, fill=NAVY, anchor="lm")
            d.text((w - pad + dx, yy + rh / 2), r[1], font=fr, fill=GREEN if len(r) < 3 or r[2] else (176, 58, 46), anchor="rm")
    elif k == "days":    # total days, n lit
        tot, lit = c["total"], c["lit"]; cols = 7; rw = (w - 2 * pad) / cols; rr = math.ceil(tot / cols); rh = min(rw, (bot - y) / rr); cell = min(rw, rh) * .8
        on = set(c.get("on") or [round(i * (tot - 1) / max(1, lit - 1)) for i in range(lit)])
        for i in range(tot):
            if t * 22 < i: break
            cx = pad + (i % cols + .5) * rw; cy = y + (i // cols + .5) * rh
            d.rounded_rectangle((cx - cell / 2, cy - cell / 2, cx + cell / 2, cy + cell / 2), 16, fill=GREEN if i in on else (205, 208, 212))
    elif k == "jar":     # cross-section of a buried qvevri wine jar; the wine rises
        g = y + 70; cx = w / 2; jw, jh = min(230, w * .27), bot - g - 30
        d.rectangle((0, g, w, bot + 10), fill=(150, 112, 78)); d.rectangle((0, g, w, g + 16), fill=(98, 120, 72))
        prof = [(.30, 0), (.34, .05), (.62, .16), (.92, .32), (1, .46), (.94, .62), (.70, .80), (.38, .93), (.14, 1)]
        sh = [(cx - a * jw, g - 18 + b * jh) for a, b in prof] + [(cx + a * jw, g - 18 + b * jh) for a, b in reversed(prof)]
        d.polygon(sh, fill=(201, 128, 82)); inn = [(cx + (px - cx) * .88, g + (py - g) * .96 + 6) for px, py in sh]
        m = Image.new("L", (w, h)); ImageDraw.Draw(m).polygon(inn, fill=255); lv = g + jh * (1 - .82 * ease(t / 2.2)); ImageDraw.Draw(m).rectangle((0, 0, w, lv), fill=0)
        im.paste(Image.new("RGBA", (w, h), (126, 36, 58, 255)), (0, 0), m); d.ellipse((cx - .42 * jw, g - 40, cx + .42 * jw, g - 4), fill=(120, 120, 118))
        for txt, yy, side in c.get("labels", []):
            f = font(40, "bold"); ty = g - 22 + yy * (jh + 20); tx = cx + side * (jw + 60); d.text((tx, ty), txt, font=f, fill=WHITE if yy > .12 else NAVY, anchor="lm" if side > 0 else "rm")
    elif k == "ticket":  # a drawn ticket with a stamp: name, price, stamp
        a = pop(t / .4); tw, th = w - 2 * pad, min(430, bot - y); ty = (y + bot - th) / 2; d.rounded_rectangle((pad, ty, pad + tw, ty + th), 28, fill=WHITE, outline=NAVY, width=6)
        for yy in range(int(ty) + 24, int(ty + th) - 20, 34): d.line((pad + tw * .72, yy, pad + tw * .72, yy + 18), fill=NAVY, width=5)
        f = font(58 if not L else 64); yy = ty + 50
        for ln in wrap(d, c["name"], f, tw * .66): d.text((pad + 40, yy), ln, font=f, fill=NAVY); yy += 70
        d.text((pad + 40, yy + 22), c["price"], font=font(110), fill=GREEN); d.text((pad + tw * .86, ty + th / 2), "1", font=font(120), fill=NAVY, anchor="mm")
        if c.get("stamp") and t > .7:
            st = Image.new("RGBA", (int(tw), int(th))); sd = ImageDraw.Draw(st); f = font(84); sw = sd.textlength(c["stamp"], font=f); cx, cy = tw * .56, th * .72
            sd.rounded_rectangle((cx - sw / 2 - 30, cy - 58, cx + sw / 2 + 30, cy + 58), 16, outline=(190, 48, 40, 255), width=10); sd.text((cx, cy), c["stamp"], font=f, fill=(190, 48, 40, 255), anchor="mm"); st = st.rotate(8, resample=Image.BICUBIC)
            im.paste(st, (pad, int(ty)), st)
    elif k == "octagon": # plan of an eight-sided tomb
        cx, cy, r = w / 2, (y + bot) / 2, min(w, bot - y) * .36; a = ease(t / 1.2)
        for q, col, wd in ((1, NAVY, 14), (.78, (120, 140, 170), 8)):
            pts = [(cx + r * q * math.cos(math.pi / 8 + i * math.pi / 4), cy + r * q * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(9)]; d.line(pts[:2 + int(7 * a)], fill=col, width=wd, joint="curve")
        d.rounded_rectangle((cx - r * .22, cy - r * .42, cx + r * .22, cy + r * .42), 12, outline=GREEN, width=8)
        if t > 1.0 and c.get("note"): d.text((cx, cy), c["note"], font=font(90), fill=GREEN, anchor="mm", stroke_width=10, stroke_fill=PAPER)
    elif k == "route":   # pts: [name, lon, lat, dx, dy]; legs: [i, j, label]; upto: number of legs already drawn; schematic, no borders
        P = c["pts"]; lons = [p[1] for p in P]; lats = [p[2] for p in P]; kx = math.cos(math.radians(sum(lats) / len(lats)))
        bx0, by0, bx1, by1 = pad + 70, y + 60, w - pad - 90, bot - 60; gx = (max(lons) - min(lons)) * kx or 1; gy = (max(lats) - min(lats)) or 1
        s = min((bx1 - bx0) / gx, (by1 - by0) / gy); ox = (bx0 + bx1) / 2 - gx * s / 2; oy = (by0 + by1) / 2 + gy * s / 2
        xy = [(ox + (a - min(lons)) * kx * s, oy - (b - min(lats)) * s) for a, b in zip(lons, lats)]; legs = c.get("legs", []); up = c.get("upto", 0)
        labs = []
        for m, g in enumerate(legs):      # [from, to, label, dx, dy]
            i, j, lab = g[:3]; a = 1 if m < up else ease((t - .7 * (m - up)) / .7)
            if a <= 0: continue
            (xa, ya), (xb, yb) = xy[i], xy[j]; d.line((xa, ya, xa + (xb - xa) * a, ya + (yb - ya) * a), fill=GREEN if m >= up else (150, 165, 185), width=10)
            if a >= 1 and lab: labs.append((lab, (xa + xb) / 2 + (g[3] if len(g) > 3 else 0), (ya + yb) / 2 + (g[4] if len(g) > 4 else 0)))
        for lab, mx, my in labs:
            f = font(34, "bold"); tw = d.textlength(lab, font=f)
            d.rounded_rectangle((mx - tw / 2 - 14, my - 26, mx + tw / 2 + 14, my + 24), 14, fill=GOLD); d.text((mx, my - 1), lab, font=f, fill=NAVY, anchor="mm")
        for (x, yy), p in zip(xy, P):
            d.ellipse((x - 15, yy - 15, x + 15, yy + 15), fill=NAVY, outline=WHITE, width=4); dx, dy = (p[3], p[4]) if len(p) > 4 else (0, -44)
            d.text((x + dx, yy + dy), p[0], font=font(38, "bold"), fill=NAVY, anchor="mm" if not dx else ("lm" if dx > 0 else "rm"), stroke_width=4, stroke_fill=PAPER)
    full.paste(im, (0, top)); return np.array(full)

# ---------- timeline ----------
def chunks(text, a, b, long):
    ws = text.split(); out, cur = [], []; n, m = (9, 46) if long else (4, 20)
    for wd in ws:
        if cur and (len(cur) >= n or len(" ".join(cur + [wd])) > m): out.append(cur); cur = []
        cur.append(wd)
        if wd[-1] in ".?!:": out.append(cur); cur = []
    if cur: out.append(cur)
    tot = sum(len(" ".join(c)) + 3 for c in out); t = a; r = []
    for c in out: d = (b - a) * (len(" ".join(c)) + 3) / tot; r.append((t, t + d, " ".join(c))); t += d
    return r

def srt_time(t): ms = int(round(t * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

def speak(txt): return txt.replace("Türkiye", "Turkey").replace("→", "to")

def build(spec_f, voice=True, sheet=False):
    sp = json.loads(pathlib.Path(spec_f).read_text(encoding="utf-8")); C = Canvas(sp["format"]); OUT.mkdir(parents=True, exist_ok=True); cl = clips()
    t = 0.0; placed, caps, chap = [], [], []
    for s in sp["shots"]:
        say = s.get("say", "").strip()
        if say and voice: wav, sec = V.synth(speak(s.get("tts", say)), "travel")
        else: wav, sec = None, (len(say.split()) / 2.65 if say else 0)
        lead = s.get("lead", 0.0 if t == 0 else .06); s["t0"] = t; dur = max(lead + sec + s.get("pad", .22 if not C.long else .38), s.get("min", .8))
        if wav: placed.append((t + lead, wav))
        if say: caps += chunks(say, t + lead, t + lead + sec, C.long)
        if s.get("chapter"): chap.append((t, s["chapter"]))
        t += dur; s["t1"] = t
    total = t; music = OUT / f"music-{int(total)+3}-{sp.get('seed', 7)}.wav"
    base = OUT / sp["id"]
    (base.with_suffix(".en.srt")).write_text("\n".join(f"{i+1}\n{srt_time(a)} --> {srt_time(b)}\n{x}\n" for i, (a, b, x) in enumerate(caps)), encoding="utf-8")
    words = sum(len(s.get("say", "").split()) for s in sp["shots"])
    (base.with_suffix(".info.json")).write_text(json.dumps({"seconds": round(total, 2), "words": words, "chapters": [[round(a, 1), n] for a, n in chap], "cues": [[round(a, 2), round(b, 2), x] for a, b, x in caps]}, ensure_ascii=False), encoding="utf-8")
    aud = base.with_suffix(".wav")
    if voice:
        if not music.exists(): make_music.main(str(music), total + 2, sp.get("seed", 7))
        V.mix(placed, total, music, aud)
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{C.W}x{C.H}", "-r", str(FPS), "-i", "-"]
    if voice: cmd += ["-i", str(aud), "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-map_metadata", "-1", "-shortest", str(base.with_suffix(".mp4"))]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE); cap_c = {}; n_total = int(total * FPS); shots_f = []; fi = 0; place = sp.get("place", ""); thumbs = []; cue_ts = sp.get("subscribe", SC.times(total, C.long)) or []   # spec "subscribe": [seconds] or false
    cx, cy = SC.pos(C.long, sp.get("subscribe_y"))
    for si, s in enumerate(sp["shots"]):
        f0, f1 = int(round(s["t0"] * FPS)), min(n_total, int(round(s["t1"] * FPS))); n = f1 - f0; place = s.get("place", place); tg = tag_img(place, C) if place else None
        reader = None; seg = []
        if s.get("clip"):
            c = s["clip"]; vf = f"scale={C.W}:{C.H}:force_original_aspect_ratio=increase:flags=lanczos,crop={C.W}:{C.H},fps={FPS}"
            if c.get("slow"): vf = f"setpts={c['slow']}*PTS," + vf
            reader = subprocess.Popen([FF, "-loglevel", "error", "-ss", str(c.get("at", 0)), "-i", str(cl[c["f"]]), "-an", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        else:
            im = s["img"] if isinstance(s["img"], list) else [s["img"]]; mv = s.get("move"); mv = mv if isinstance(mv, list) else [mv] * len(im)
            for j, nm in enumerate(im):
                b, foc = load(nm); b = prescale(b, C)
                if s.get("card"):
                    b = cv2.resize(b, (max(2, b.shape[1] // 8), max(2, b.shape[0] // 8)), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(b, (0, 0), 5); b = cv2.resize(b, None, fx=8, fy=8); b = (b * .55).astype(np.uint8)
                seg.append((b, *rects(b.shape, C, mv[j], foc)))
        big = big_img(s["big"], C, s.get("hl", "")) if s.get("big") else None; last = None; cd = None
        for i in range(n):
            ts = i / FPS
            if reader:
                raw = reader.stdout.read(C.W * C.H * 3)
                if len(raw) == C.W * C.H * 3: last = np.frombuffer(raw, np.uint8).reshape(C.H, C.W, 3)
                fr = last.copy()
                if s.get("card"): fr = cv2.GaussianBlur(cv2.resize(fr, (C.W // 8, C.H // 8)), (0, 0), 4); fr = (cv2.resize(fr, (C.W, C.H)) * .55).astype(np.uint8)
            else:
                m = len(seg); j = min(m - 1, i * m // n); a0, a1 = j * n / m, (j + 1) * n / m; u = (i - a0) / max(1, a1 - a0); b, r0, r1 = seg[j]; r = [p + (q - p) * u for p, q in zip(r0, r1)]
                fr = crop(b, r, C)
            if not s.get("card"): fr = (fr * C.shade).astype(np.uint8)
            if s.get("card"):
                if cd is None or ts < 4.5: cd = card(C, s["card"], ts)
                a = pop(ts / .25); blend(fr, cd, C.card[0], C.card[1] + int((1 - a) * 40), a)
            if tg is not None and not (s.get("card") and s["card"]["kind"] == "title"): blend(fr, tg, 70 if C.long else 70, 44 if C.long else 232)
            if big is not None:
                a = 1.0 if si == 0 else pop(ts / .22); blend(fr, big, 62, (120 if C.long else 318) + int((1 - a) * 30), a)
            now = (f0 + i) / FPS
            for a, b_, x in caps:
                if a <= now < b_:
                    if x not in cap_c: cap_c[x] = cap_img(x if C.long else x.upper(), C.capsize)
                    o = cap_c[x]
                    if o.shape[1] > C.W - 120 - (0 if C.long else 70): k = (C.W - 120 - (0 if C.long else 70)) / o.shape[1]; o = cap_c[x] = cv2.resize(o, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
                    blend(fr, o, (C.W - o.shape[1]) // 2 - (0 if C.long else 25), C.capy - o.shape[0] // 2); break
            cue = SC.overlay(now, cue_ts, C.long)
            if cue is not None: blend(fr, np.array(cue), cx, cy)
            ff.stdin.write(fr.tobytes())
            if i == int(n * .6): thumbs.append(cv2.resize(fr, (480, 270) if C.long else (270, 480)))
        if reader: reader.stdout.close(); reader.kill()
    ff.stdin.close(); rc = ff.wait()
    if rc: raise SystemExit(f"{sp['id']}: ffmpeg failed")
    cols = 6; h, w = thumbs[0].shape[:2]; thumbs += [np.zeros_like(thumbs[0])] * ((-len(thumbs)) % cols)
    cv2.imencode(".jpg", np.vstack([np.hstack(thumbs[i:i + cols]) for i in range(0, len(thumbs), cols)]))[1].tofile(str(base.with_suffix(".sheet.jpg")))
    print(f"{sp['id']}: {total:.1f} s, {words} words, {len(sp['shots'])} shots")
    return total

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a: sys.exit(__doc__)
    for f in a: build(f, "--novoice" not in sys.argv)
