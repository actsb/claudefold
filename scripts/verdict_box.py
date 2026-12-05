#!/usr/bin/env python3
"""The 3-second verdict box at the top of a post (owner request, 2026-12-05): top pick and why, three dated lines
(price line, the cost or model-number trap), "See today's price on Amazon" + "Jump to the comparison", and the
Associates disclosure. Data: brand/verdict-boxes.json, keyed by the post folder name; every line must already be in
the post with its source (the box only repeats the post's own facts, so it is never the first place a number appears).

  python3 scripts/verdict_box.py posts/<dir> [...]   # (re)writes the box in src/00-easy.html and post.html; idempotent
  python3 scripts/verdict_box.py --all

The Amazon link is the top card's own CTA in cards.json (first card). The box goes right above the Key-takeaways box.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = ROOT / "brand" / "verdict-boxes.json"
A, B = "<!--VERDICT-BOX-->", "<!--/VERDICT-BOX-->"

def esc(s): return html.escape(s, quote=False)

def box(c, amazon, anchor):
    lis = "".join(f'<li style="margin-bottom:6px;"><strong>{esc(k)}:</strong> {esc(v)}</li>' for k, v in c["lines"])
    return (f'{A}<div class="vp-verdict" style="background:#F7FAF8;border:2px solid #1B2A41;border-radius:12px;padding:18px 20px;margin:16px 0 22px;color:#1B2A41;">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;border-bottom:1px solid #cfd8dc;padding-bottom:8px;">'
            f'<span style="background:#1B2A41;color:#fff;font-size:12px;font-weight:800;letter-spacing:1px;padding:4px 10px;border-radius:4px;text-transform:uppercase;">⚡ The 3-second verdict</span>'
            f'<span style="font-size:13px;color:#555;font-weight:600;">Prices checked {esc(c["checked"])}</span></div>'
            f'<p style="font-size:18px;line-height:1.5;font-weight:700;margin:0 0 12px;">🏆 Top pick: <span style="color:#1E8E5A;">{esc(c["pick"])}</span>: {esc(c["why"])}</p>'
            f'<ul style="margin:0 0 16px;padding-left:20px;font-size:16px;line-height:1.55;color:#333;">{lis}</ul>'
            f'<p style="font-size:12.5px;color:#666;margin:0 0 10px;">Paid link: as an Amazon Associate, Verdict Picks earns from qualifying purchases. Not sponsored. The prices above are from other stores on the date shown; Amazon shows its own price.</p>'
            f'<div style="display:flex;flex-wrap:wrap;gap:10px;">'
            f'<a href="{html.escape(amazon)}" target="_blank" rel="nofollow sponsored noopener" style="display:inline-block;background:#F59E0B;color:#1B2A41;font-size:16px;font-weight:800;text-decoration:none;padding:12px 20px;border-radius:6px;border:1px solid #D97706;">See today\'s price on Amazon (paid link) →</a>'
            f'<a href="#{anchor}" style="display:inline-block;background:#fff;color:#1B2A41;font-size:15px;font-weight:700;text-decoration:none;padding:11px 16px;border-radius:6px;border:1px solid #94A3B8;">Jump to the comparison ↓</a></div>'
            f'</div>{B}\n')

def apply(d):
    d = pathlib.Path(d); cfg = json.loads(CFG.read_text(encoding="utf-8")).get(d.name)
    if not cfg: print(f"{d.name}: no entry in {CFG.name}"); return
    amazon = json.loads((d / "cards.json").read_text(encoding="utf-8"))["cards"][0]["cta"]
    anchor = cfg.get("anchor") or "vp-table"
    for f in (d / "src" / "00-easy.html", d / "post.html"):
        t = f.read_text(encoding="utf-8")
        t = re.sub(re.escape(A) + ".*?" + re.escape(B) + "\n?", "", t, flags=re.S)
        if anchor == "vp-table" and 'id="vp-table"' not in t:     # the first comparison table
            k = min((j for j in (t.find('<div class="vp-gridwrap"'), t.find('<div style="overflow-x:auto;')) if j >= 0), default=-1)
            if k >= 0: t = t[:k] + '<div id="vp-table"' + t[k + 4:]
        i = t.find('<div class="vp-key"')
        if i < 0: print(f"{f}: no Key-takeaways box, skipped"); continue
        t = t[:i] + box(cfg, amazon, anchor) + t[i:]
        f.write_text(t, encoding="utf-8")
    print(f"{d.name}: verdict box written (#{anchor})")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--all"]: a = [f"posts/{k}" for k in json.loads(CFG.read_text(encoding="utf-8"))]
    for x in a: apply(ROOT / x if not pathlib.Path(x).is_absolute() else x)
