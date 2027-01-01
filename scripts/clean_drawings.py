#!/usr/bin/env python3
"""Take the sentences about drawings out of a post's source (owner, December 31, 2026: real photos only).
  python3 scripts/clean_drawings.py posts/<dir> [...]     then assemble / build / check as usual
Run it on a post before its first rebuild after the change; the ten index-test posts wait until 2027-01-16."""
import pathlib, re, sys

RULES = [
    (r" \(Vera, our host, is an illustrated persona\)", ""),
    (r"What is Vera's 10-second verdict\?", "What is our 10-second verdict?"), (r"Vera's 10-second verdict", "Our 10-second verdict"),
    (r" Vera, our host, is an illustration\.", ""),
    (r"; a (?:new )?comic(?: \(Episode \d+\))?(?=[.;])", ""), (r", (a new three-year cost) and a comic \(Episode \d+\)", r" and \1"),
    (r" The illustrations and the comic are ours \(comic art generated with AI\)\.", ""),
    (r" The illustrations are ours, not product photos; the comic's art is AI-generated\.", ""),
    (r",? and the illustrations are ours, not product photos\.", "."), (r" The illustrations are ours, not product photos\.", ""),
    (r" The comic(?:'|&rsquo;)s art is AI-generated and its characters are fictional\.", ""), (r" The comic&rsquo;s characters are fictional and its art is AI-generated\.", ""),
    (r" The comic is fictional and drawn with AI\.", ""), (r"; other illustrations are ours, and the comic's art is AI-generated\.", "."),
    (r"; the (?:product tiles and )?drawings are ours(?:, not product photos)?\.", "."),
    (r"(, we did not test these \w+), and the drawings are ours(?:, not product photos)?\.", r"\1."),
    (r", the drawings and the comic are ours, not product photos, and nothing", ", and nothing"),
    (r" The comic and drawings are ours, made with AI art; the TOPDON tile is not a product photo, and the NOCO photo is", " The NOCO photo is"),
    (r" The comic and drawings are ours, made with AI art; the product tiles are not product photos\.", ""),
    (r" and no allowed press photos, so the cards show name tiles, not product photos\.", "."),
    (r" We found no maker press photos that allow editorial use, so the cards show name tiles, not product photos\.", ""),
    (r"; the other mixers are shown as name tiles\.", "."), (r" The products are shown as name tiles because we found no photo we may use\.", ""),
    (r" We found no press photos we are allowed to use, so the products appear as name tiles\.", ""),
    (r"; the other robots show name tiles because we found no press photo we could use\.", "."),
    (r"; the illustrations are ours\.", "."), (r"The plan, the animatic, the illustrations and the cost example are ours", "The plan, the animatic and the cost example are ours"),
    (r"; the app tiles are our own drawings\.", "."), (r"The flowchart is the short version; the table maps", "The first table is the short version; the second maps"),
    (r" Bedsure offers no press photos, so the pictures here are our own illustrations\.", ""),
]


def main(dirs):
    for a in dirs:
        n = 0
        for f in sorted((pathlib.Path(a) / "src").glob("0[0-9]-*.html")):
            t = new = f.read_text(encoding="utf-8")
            for pat, rep in RULES:
                new, k = re.subn(pat, rep, new); n += k
            if new != t: f.write_text(new, encoding="utf-8", newline="\n")
        print(f"{pathlib.Path(a).name}: {n} sentences changed")


if __name__ == "__main__":
    main(sys.argv[1:])
