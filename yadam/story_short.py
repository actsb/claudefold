#!/usr/bin/env python3
"""story_short: build a 9:16 folktale Short from still images + one narration clip per scene.
House style: big subtitles at the bottom, 0.5 s dissolves, slow push-in on each still,
background music well under the narration. Narration/subtitle text is written by Claude.

Usage:
  python3 yadam/story_short.py OUT.mp4 --img a.png b.png ... --vo a.wav b.wav ... --text lines.txt \
      [--bgm music.mp3 --bgm-db -20] [--font "Noto Sans CJK KR"] [--font-size 74] [--speed 1.15]
lines.txt: one subtitle per line, same order as --img/--vo. A '|' in a line forces a line break.
"""
import argparse, os, subprocess, tempfile

XF, LEAD, TAIL = 0.5, 0.15, 0.55   # dissolve, silence before / after each line

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def at(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out")
    ap.add_argument("--img", nargs="+", required=True); ap.add_argument("--vo", nargs="+", required=True)
    ap.add_argument("--text", required=True); ap.add_argument("--bgm", default=""); ap.add_argument("--bgm-db", type=float, default=-20)
    ap.add_argument("--font", default="Noto Sans CJK KR"); ap.add_argument("--font-size", type=int, default=74)
    ap.add_argument("--margin-v", type=int, default=170)
    ap.add_argument("--speed", type=float, default=1.0, help="narration tempo (1.0-1.3), pitch kept")
    ap.add_argument("--wide", action="store_true", help="16:9 1920x1080 for long videos: still in the middle over a blurred copy, subtitles across the full width")
    a = ap.parse_args()
    lines = [l.rstrip("\n") for l in open(a.text, encoding="utf-8") if l.strip()]
    assert len(a.img) == len(a.vo) == len(lines), "need the same number of images, voice clips and lines"
    tmp = tempfile.mkdtemp()
    # trim silence at both ends of each narration clip
    vos = []
    for i, v in enumerate(a.vo):
        o = os.path.join(tmp, f"v{i}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-af",
                        f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={a.speed},aresample=48000",
                        "-ac", "2", o], check=True)
        vos.append(o)
    vlen = [dur(v) for v in vos]
    seg = [LEAD + l + TAIL + (XF if 0 < i else 0) for i, l in enumerate(vlen)]   # each segment overlaps the previous by XF
    seg[-1] += 0.6
    starts, t = [], 0.0
    for i, d in enumerate(seg):
        starts.append(t if i == 0 else t - XF); t = starts[-1] + d
    total = t
    # subtitles on a real 1080x1920 canvas
    CW, CH = (1920, 1080) if a.wide else (1080, 1920)
    fs, mv, ml = (int(a.font_size * 0.85), 55, 160) if a.wide else (a.font_size, a.margin_v, 60)
    ass = os.path.join(tmp, "s.ass")
    with open(ass, "w", encoding="utf-8") as f:
        f.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {CW}\nPlayResY: {CH}\nWrapStyle: 0\n\n[V4+ Styles]\n"
                "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,"
                "ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
                f"Style: D,{a.font},{fs},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,2,2,{ml},{ml},{mv},1\n\n"
                "[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
        for i, l in enumerate(lines):
            s0 = starts[i] + (XF if i else 0) + LEAD - 0.1
            s1 = s0 + vlen[i] + 0.5
            f.write(f"Dialogue: 0,{at(s0)},{at(s1)},D,,0,0,0,,{l.replace('|', chr(92) + 'N')}\n")
    inputs, fc = [], []
    for i, (img, d) in enumerate(zip(a.img, seg)):
        n = int(round(d * 30))
        inputs += ["-loop", "1", "-t", f"{d:.3f}", "-i", img]
        zp = f"zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}"
        if a.wide:
            fc.append(f"[{i}:v]split[p{i}][q{i}];[p{i}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=40,eq=brightness=-0.18,"
                      f"fps=30,setsar=1[bg{i}];[q{i}]scale=668:1188,{zp}:s=608x1080:fps=30,setsar=1[fg{i}];"
                      f"[bg{i}][fg{i}]overlay=(W-w)/2:0:shortest=1,format=yuv420p[v{i}]")
        else:
            fc.append(f"[{i}:v]scale=1188:2112,{zp}:s=1080x1920:fps=30,setsar=1,format=yuv420p[v{i}]")
    v = "[v0]"
    for i in range(1, len(seg)):
        fc.append(f"{v}[v{i}]xfade=transition=fade:duration={XF}:offset={starts[i]:.3f}[x{i}]"); v = f"[x{i}]"
    fc.append(f"{v}subtitles='{ass}'[vs]")
    k = len(seg)
    for i, vo in enumerate(vos):
        inputs += ["-i", vo]
        ms = int((starts[i] + (XF if i else 0) + LEAD) * 1000)
        fc.append(f"[{k + i}:a]adelay={ms}|{ms}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(vos)))
    fc.append(f"{mix}amix=inputs={len(vos)}:normalize=0,apad[voice]")
    au = "[voice]"
    if a.bgm:
        inputs += ["-stream_loop", "-1", "-i", a.bgm]
        fc.append(f"[{k + len(vos)}:a]aresample=48000,aformat=channel_layouts=stereo,volume={a.bgm_db}dB[bg];[voice][bg]amix=inputs=2:duration=first:normalize=0[mx]")
        au = "[mx]"
    fc.append(f"{au}atrim=0:{total:.3f},afade=t=out:st={total - 1:.3f}:d=1[aout]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vs]", "-map", "[aout]",
                    "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", a.out], check=True)
    print(f"wrote {a.out} ({total:.1f}s)")

if __name__ == "__main__":
    main()
