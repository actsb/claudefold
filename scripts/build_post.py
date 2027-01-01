#!/usr/bin/env python3
"""Write post.html from post.src.html. Drawings are no longer inlined (owner, December 31, 2026): assemble_post.py turns
them into tables and lists.

Usage: python3 scripts/build_post.py posts/<slug>
"""
import re, sys, pathlib

def main(post_dir: str) -> None:
    d = pathlib.Path(post_dir)
    out = (d / "post.src.html").read_text(encoding="utf-8")
    left = re.findall(r"<!--(?:SVG|STRIP|HOST|TOON):[^>]*-->", out)
    if left: sys.exit(f"drawing markers left in {d.name}: {left[:5]} (run assemble_post.py)")
    (d / "post.html").write_text(out, encoding="utf-8")
    print(f"wrote {d/'post.html'} ({len(out):,} bytes)")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "posts/2026-09-best-robot-vacuums")
