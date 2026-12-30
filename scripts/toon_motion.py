#!/usr/bin/env python3
"""Animate a comic's panels: one moving clip per art panel, from the panel's own picture (owner request, 2026-12-30).

  python3 scripts/toon_motion.py posts/<dir> [--panels 1,2,5] [--only 3,5]   (panel 0 is the cover) [--force] [--dry-run]

Google Gemini Omni 1.2 Flash turns posts/<dir>/toon-art/<id>-pNN.jpg into posts/<dir>/toon-motion/<id>-pNN.mp4 (9:16, 720p,
24 fps, no sound used). toon_shorts.py plays these clips instead of the still pictures; a panel without a clip falls back to
the still picture, so a failed clip never blocks a Short. The panels are youtube.json's "short_panels" unless --panels is given.
What moves is the panel's "motion" line in webtoon.json (one action, 3 to 4 seconds); without it a gentle default is used.

Cost (Google's pricing page, read 2026-12-30): about $0.07 per second at 720p, so 8 clips of 4 s are about $2.30. Existing
clips are kept unless --force or --only names the panel, so a rerun costs nothing.
The API key is never read here: the session's proxy injects it (on the PC it comes from GEMINI_API_KEY).
"""
import base64, concurrent.futures as cf, json, os, pathlib, sys, time, urllib.error, urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = os.environ.get("TOON_VIDEO_MODEL", "gemini-omni-1.2-flash")
RATE = 0.07      # US dollars per second of 720p video
SECONDS = 4
RULES = ("Animate this exact comic illustration as a hand-drawn 2D animated cartoon. The first frame is this picture. Keep the same characters, faces, "
         "hair, clothes, objects, colors and clean line-art style in every frame. In a single unbroken shot, no scene cuts, the camera almost still. "
         "Fill the whole vertical frame with the scene: continue the room naturally above and below, no black bars, no borders, no blurred bands. "
         "Lively, funny, readable acting with clear body movement, not just a camera zoom. Nobody new appears, nothing morphs, each person has two "
         "arms and two hands. Absolutely no text, letters, numbers, captions, speech bubbles, logos or watermarks. No speech: mouths do not talk. ")
DEFAULT = "The characters move naturally: they blink, breathe, shift their weight and react to each other; hair and small objects move a little."

def clip(img, motion, seconds=SECONDS, aspect="9:16"):
    body = json.dumps({"model": MODEL, "store": False, "stream": False, "background": False,
                       "input": [{"type": "image", "data": base64.b64encode(pathlib.Path(img).read_bytes()).decode(), "mime_type": "image/jpeg"},
                                 {"type": "text", "text": (RULES if aspect == "9:16" else RULES.replace("vertical frame", "wide frame").replace("above and below", "to the sides")) + "ACTION: " + (motion or DEFAULT)}],
                       "response_format": {"type": "video", "aspect_ratio": aspect, "resolution": "720p", "duration": f"{seconds}s"}}).encode()
    for attempt in range(3):
        try:
            req = urllib.request.Request(URL, data=body, headers={"x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy-injected"), "Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=240))
            for s in r.get("steps", []) + r.get("outputs", []):
                for c in [s] + (s.get("content") or []):
                    if isinstance(c, dict) and c.get("type") == "video" and c.get("data"): return base64.b64decode(c["data"])
            print("  no video in the response:", json.dumps(r)[:300]); return None      # a filtered request is not retried
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]; print(f"  HTTP {e.code} {msg}")
            if e.code not in (429, 500, 502, 503, 504): return None
        except (urllib.error.URLError, TimeoutError) as e: print("  retry:", e)
        time.sleep(8 * (attempt + 1))

def save(v, mp4):
    """Keep the clip without its sound, compressed (about 0.5 MB instead of 2.5 MB): a year of Shorts has to fit in the repository."""
    import shutil, subprocess
    ff = os.environ.get("FFMPEG") or shutil.which("ffmpeg"); mp4 = pathlib.Path(mp4); mp4.parent.mkdir(parents=True, exist_ok=True)
    if not ff: mp4.write_bytes(v); return
    raw = mp4.with_suffix(".raw.mp4"); raw.write_bytes(v)
    r = subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(raw), "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p", str(mp4)])
    if r.returncode: mp4.write_bytes(v)
    raw.unlink()

def animate(img, mp4, motion=None, aspect="16:9", seconds=5):
    """One cached clip from one picture (the long-form's intro and cold opens, toon_season.py). None if it fails."""
    mp4 = pathlib.Path(mp4)
    if not mp4.exists():
        v = clip(img, motion, seconds, aspect); print("motion", mp4.name, f"about ${seconds * RATE:.2f}" if v else "FAILED: still picture used")
        if not v: return None
        save(v, mp4)
    return mp4

def main(d, panels=None, only=None, force=False, dry=False):
    d = pathlib.Path(d); spec = json.loads((d / "webtoon.json").read_text(encoding="utf-8")); sid = spec["id"]
    yt = json.loads((d / "youtube.json").read_text(encoding="utf-8")) if (d / "youtube.json").exists() else {}
    want = only or panels or yt.get("short_panels") or range(1, len(spec["panels"]) + 1)
    out = d / "toon-motion"; out.mkdir(exist_ok=True); jobs = []
    for n in want:
        img = d / "toon-art" / f"{sid}-p{n:02d}.jpg"; mp4 = out / f"{sid}-p{n:02d}.mp4"
        if img.exists() and (force or only or not mp4.exists()): jobs.append((n, img, mp4, spec["panels"][n - 1].get("motion")))
    cover = pathlib.Path(__file__).resolve().parent.parent / "shorts" / "thumbs" / f"art-{sid}-cover.jpg"      # the Short's first shot
    cmp4 = out / f"{sid}-cover.mp4"
    if cover.exists() and yt.get("thumb") and (0 in (only or [0])) and (force or only or not cmp4.exists()): jobs.append((0, cover, cmp4, yt["thumb"].get("motion")))
    print(f"{len(jobs)} clips of {SECONDS} s, about ${len(jobs) * SECONDS * RATE:.2f}")
    if dry or not jobs: return
    def one(j):
        n, img, mp4, motion = j; t = time.time(); v = clip(img, motion)
        if v: save(v, mp4)
        return f"panel {n:02d}: " + (f"{mp4.name} ({mp4.stat().st_size // 1024} KB, {time.time() - t:.0f} s)" if v else "FAILED, the Short uses the still picture")
    with cf.ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, jobs): print(line, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    def nums(k): return [int(x) for x in a[a.index(k) + 1].split(",")] if k in a else None
    main(a[0], nums("--panels"), nums("--only"), "--force" in a, "--dry-run" in a)
