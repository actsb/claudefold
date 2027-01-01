#!/usr/bin/env python3
"""Covers and pins are real photos (owner, December 31, 2026: no drawings anywhere). This name is kept for old notes and
runs scripts/photo_cover.py, which writes the cover, the pin and the guide-card picture together and stops when the post
has no real photo.
Usage: python3 scripts/make_cover.py posts/<slug>
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import photo_cover

if __name__ == "__main__":
    photo_cover.main(sys.argv[1:])
