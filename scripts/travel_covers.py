#!/usr/bin/env python3
"""Travel post covers (the owner's photo with a short title) and the photo set to place in Blogger's storage.
Reads brand/travel-posts.json; writes .local/travel/covers/cover-<slug>.jpg and .local/travel/upload/*.jpg (git-ignored)."""
import json, pathlib, sys
from PIL import Image, ImageDraw
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import travel_video as T
L = T.ROOT / ".local" / "travel"; W, H = 1600, 840

def main():
    cov, up = L / "covers", L / "upload"; cov.mkdir(exist_ok=True); up.mkdir(exist_ok=True)
    for p in json.loads((T.ROOT / "brand" / "travel-posts.json").read_text(encoding="utf-8"))["posts"]:
        c = p["cover"]; im = Image.open(T.PH / f"{c['photo']}.jpg").convert("RGB"); k = max(W / im.width, H / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        fx, fy = c.get("focus", [.5, .5]); x, y = int((im.width - W) * fx), int((im.height - H) * fy); im = im.crop((x, y, x + W, y + H))
        g = Image.new("L", (W, 1)); g.putdata([int(max(0, 215 - 300 * i / W)) for i in range(W)]); im.paste(Image.new("RGB", (W, H), T.NAVY), (0, 0), g.resize((W, H)))
        d = ImageDraw.Draw(im); f = T.font(112); lines = T.wrap(d, c["text"], f, 900); y = H / 2 - len(lines) * 64 + 20
        d.rounded_rectangle((90, y - 96, 90 + d.textlength(c["tag"], font=T.font(38, "bold")) + 48, y - 34), 31, fill=T.GREEN); d.text((114, y - 67), c["tag"], font=T.font(38, "bold"), fill=T.WHITE, anchor="lm")
        for ln in lines: d.text((90, y), ln, font=f, fill=T.WHITE); y += 128
        d.text((90, H - 74), "Verdict Picks · our own photos and timings", font=T.font(30, "bold"), fill=(225, 230, 236))
        im.save(cov / f"cover-{p['slug']}.jpg", quality=90); im.save(up / f"cover-{p['slug']}.jpg", quality=88)
        for n in p["photos"]:
            q = Image.open(T.PH / f"{n}.jpg").convert("RGB"); q.thumbnail((1600, 1600), Image.LANCZOS); q.save(up / f"{n}.jpg", quality=86)
    print(len(list(up.glob("*.jpg"))), "files to upload")
if __name__ == "__main__": main()
