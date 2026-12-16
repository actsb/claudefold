#!/usr/bin/env python3
"""longform: join finished 9:16 folktale Shorts into one 16:9 long video.
A 16:9 input (story_short.py --wide, big subtitles) is used as is; a 9:16 Short sits in the middle over a blurred copy of itself; a short title card
(paper background, big title) opens the video and each chapter. 0.5 s fades between parts.

Usage:
  python3 yadam/longform.py OUT.mp4 --intro "잠들기 전 옛날이야기" --intro-sub "네 편 모음" \
      --chapter "첫 번째 이야기|천 년 묵은 지네와 두꺼비" a1.mp4 a2.mp4 \
      --chapter "두 번째 이야기|할머니와 쌀 도둑" b1.mp4 b2.mp4 ...
A '|' in a chapter title splits it into a small upper line and a big main line.
"""
import argparse, os, subprocess, tempfile

FONT = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
W, H, FPS, CARD, FADE = 1920, 1080, 30, 3.0, 0.5

def run(args):
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, check=True)

def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")

def card(out, small, big):
    vf = [f"drawtext=fontfile={FONT}:text='{esc(big)}':fontsize=110:fontcolor=0x2b2118:x=(w-tw)/2:y=(h-th)/2+30"]
    if small:
        vf.append(f"drawtext=fontfile={FONT}:text='{esc(small)}':fontsize=56:fontcolor=0x7a5c3e:x=(w-tw)/2:y=(h/2)-130")
    vf.append(f"fade=t=in:d={FADE},fade=t=out:st={CARD - FADE}:d={FADE}")
    run(["-f", "lavfi", "-i", f"color=c=0xf3ead8:s={W}x{H}:r={FPS}:d={CARD}",
         "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-t", str(CARD),
         "-vf", ",".join(vf), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
         "-c:a", "aac", "-b:a", "160k", "-shortest", out])

def wide(src, out):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().strip().split(","))
    if w > h:   # already 16:9 (story_short.py --wide): only fades
        fc = (f"[0:v]fps={FPS},scale={W}:{H},format=yuv420p,fade=t=in:d={FADE},fade=t=out:st={d - FADE:.2f}:d={FADE}[v];"
              f"[0:a]aresample=48000,afade=t=in:d={FADE},afade=t=out:st={d - FADE:.2f}:d={FADE}[aud]")
    else: fc = (f"[0:v]fps={FPS},split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.18[bg];"
          f"[b]scale=-2:{H}[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p,"
          f"fade=t=in:d={FADE},fade=t=out:st={d - FADE:.2f}:d={FADE}[v];"
          f"[0:a]aresample=48000,afade=t=in:d={FADE},afade=t=out:st={d - FADE:.2f}:d={FADE}[aud]")
    run(["-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "[aud]", "-c:v", "libx264", "-crf", "20",
         "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-ac", "2", out])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out")
    ap.add_argument("--intro", required=True); ap.add_argument("--intro-sub", default="")
    ap.add_argument("--chapter", nargs="+", action="append", required=True, metavar="TITLE FILE")
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(); parts = []
    p = os.path.join(tmp, "intro.mp4"); card(p, a.intro_sub, a.intro); parts.append(p)
    for i, ch in enumerate(a.chapter):
        title, files = ch[0], ch[1:]
        small, big = title.split("|", 1) if "|" in title else ("", title)
        p = os.path.join(tmp, f"c{i}.mp4"); card(p, small, big); parts.append(p)
        for j, f in enumerate(files):
            p = os.path.join(tmp, f"c{i}_{j}.mp4"); wide(f, p); parts.append(p)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", a.out])
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.out]))
    print(f"wrote {a.out} ({d / 60:.1f} min, {len(parts)} parts)")

if __name__ == "__main__":
    main()
