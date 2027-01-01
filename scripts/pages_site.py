#!/usr/bin/env python3
"""Build the GitHub Pages site from the repository: media and feeds only (owner decision, 2026-12-19).

  python3 scripts/pages_site.py _site          # copy what the blog, YouTube and Pinterest load into _site/
  python3 scripts/pages_site.py --list         # print what would be published, and the total size

Until December 2026 Pages served the whole branch, so every post's full text was public a second time at
actsb.github.io/claudefold/posts/<dir>/post.html, along with the repository's notes (research/index-diagnosis-2026-12-17.md).
Now .github/workflows/pages.yml runs this on every push and deploys only:
  * pictures, video, audio and subtitle files anywhere in the repository (the posts' images, Toon slices, Shorts, photos);
  * pinterest/feed.xml (Pinterest reads it) and pinterest/quick-pin.html (the owner's one-tap pin page);
  * brand/real-covers.json (which posts have a real photo cover, with its credit: the blog theme reads it).
Left out because no page links them (checked with git grep, 2026-12-19): research/, daily/, shorts/art/, shorts/thumbs/,
shorts/travel/ and the season long-forms (on YouTube). If a page starts linking one, take it out of SKIP.
Never post text: post.html, post.src.html, Markdown, JSON, scripts and notes stay in the repository only.
A path is served at the same address as before, so no published link changes.
"""
import pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MEDIA = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg", ".ico", ".mp4", ".webm", ".mov", ".m4a", ".mp3", ".wav", ".vtt", ".srt"}
FOLDERS = ("pinterest/feed.xml", "pinterest/quick-pin.html", "brand/real-covers.json")   # the feed Pinterest reads, the owner's one-tap pin page, the photo-cover list the blog theme loads
SKIP = ("research/", "daily/", "shorts/art/", "shorts/thumbs/", "shorts/travel/", "shorts/season")   # linked from no page; the long-forms live on YouTube
NEVER = {"post.html", "post.src.html"}

def published():
    files = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8").split("\0")
    for f in files:
        p = pathlib.PurePosixPath(f)
        if not f or p.name in NEVER or p.name.startswith(".") or f.startswith(SKIP) or "/toon-motion/" in f: continue
        if p.suffix.lower() in MEDIA or f.startswith(FOLDERS):
            if (ROOT / f).is_file(): yield f

def main():
    a = sys.argv[1:]
    if a == ["--list"]:
        files = list(published())
        for f in files: print(f)
        print(f"{len(files)} files, {sum((ROOT / f).stat().st_size for f in files) / 1e6:.1f} MB", file=sys.stderr)
        return
    if len(a) != 1: sys.exit(__doc__)
    out = pathlib.Path(a[0]).resolve()
    if out == ROOT or ROOT in out.parents and out.name != "_site": sys.exit("refusing to write inside the repository except to _site")
    if out.exists(): shutil.rmtree(out)
    n = size = 0
    for f in published():
        dst = out / f; dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(ROOT / f, dst)
        n += 1; size += dst.stat().st_size
    (out / ".nojekyll").write_text("")
    print(f"{n} files, {size / 1e6:.1f} MB in {out}")

if __name__ == "__main__":
    main()
