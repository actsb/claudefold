#!/usr/bin/env python3
"""No drawings in posts (owner, December 31, 2026). What used to be an infographic, a story strip or a host banner is now
text: assemble_post.py calls render() on the source and every drawing marker becomes an HTML table, an ordered list or a
plain note, or nothing when the post already says the same thing.

  <!--SVG:name|caption-->    → table or list from infographics.json, or src/fig-<name>.html written by hand
  <!--STRIP:id|caption-->    → a short list from strips.json, only when it holds a fact the rest of the post lacks
  <!--HOST:pose|a|b|c-->     → a plain note with the same lines
  <!--TOON:id-->             → removed (the YouTube Short stays, publish_blogger.py)"""
import html, json, pathlib, re

NUM = re.compile(r"\$?\d[\d,.]*\d|\d")
TH = 'style="text-align:left;padding:10px 12px;"'
TD = 'style="padding:10px 12px;border:1px solid #ddd;vertical-align:top;"'
SMALL = '<p class="vp-fact-source" style="font-size:14px;color:#555;">'
H3 = '<h3 class="vp-fact" style="color:#1B2A41;font-size:1.2em;margin:1.2em 0 .4em;">'
MARK = {"win": "✓ ", "no": "✕ ", "ok": ""}


def esc(s):
    return html.escape(html.unescape(str(s)), quote=False)


def plain(s):
    s = re.sub(r"<script.*?</script>|<!--.*?-->", " ", s, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", s)).lower().replace("’", "'")


def words(s):
    return {w for w in re.findall(r"[a-z]{4,}", plain(s))} - {"with", "that", "this", "your", "from", "when", "than", "then", "have", "into", "only", "they", "what", "real", "life", "each"}


def covered(fact, rest, share):
    """True when every number of the drawing and most of its words are already in the post's own text."""
    r = plain(rest); nums = {n.strip(".,") for n in NUM.findall(plain(fact))}; have = {n.strip(".,") for n in NUM.findall(r)}
    w = words(fact); return nums <= have and len(w & words(rest)) >= share * max(1, len(w))


def table(heads, rows):
    h = "".join(f"<th {TH}>{esc(x)}</th>" for x in heads)
    b = "".join("<tr>" + "".join(f"<td {TD}>{('<strong>' + esc(c) + '</strong>') if i == 0 else esc(c)}</td>" for i, c in enumerate(r)) + "</tr>" for r in rows)
    return ('<div style="overflow-x:auto;margin:1em 0 1.4em;"><table style="border-collapse:collapse;width:100%;font-size:16px;min-width:640px;">'
            f'<thead><tr style="background:#1B2A41;color:#fff;">{h}</tr></thead><tbody>{b}</tbody></table></div>\n')


def notes(spec, caption):
    cap = re.sub(r"\s*,?\s*(?:drawn|illustrated) by us\b", "", caption or "").strip()
    foot = (spec.get("footer") or "").strip()
    if "WRITE" in foot: foot = ""
    out = foot if not cap or words(cap) <= words(foot) else cap if not foot or words(foot) <= words(cap) else f"{cap.rstrip('.')}. {foot}"
    return f"{SMALL}{esc(out)}</p>\n" if out else ""


def figure_text(spec):
    if spec["type"] == "steps": return " ".join(f'{i["head"]}. {i["body"]}' for i in spec["items"])
    if spec["type"] == "stores": return " ".join(" ".join(str(r.get(k, "")) for k in ("store", "price", "ship", "returns", "note")) for r in spec["rows"])
    return " ".join(" ".join(map(str, r["cells"])) for r in spec["rows"])


def figure(spec, caption):
    head = f'{H3}{esc(spec["title"])}</h3>\n'
    if spec["type"] == "steps":
        body = "<ol>\n" + "".join(f'<li style="margin-bottom:.35em;"><strong>{esc(i["head"]).rstrip(".:")}:</strong> {esc(i["body"])}</li>\n' for i in spec["items"]) + "</ol>\n"
    elif spec["type"] == "stores":
        body = table(["Store", "Price seen", "Delivery", "Returns", "Note"], [[MARK.get(r.get("verdict"), "") + r["store"], r.get("price", ""), r.get("ship", ""), r.get("returns", ""), r.get("note", "")] for r in spec["rows"]])
    else:
        body = table([c["head"] for c in spec["columns"]], [[MARK.get(r.get("verdict"), "") + str(r["cells"][0])] + r["cells"][1:] for r in spec["rows"]])
    return head + body + notes(spec, caption)


def load(d, name):
    f = pathlib.Path(d) / name
    x = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    return x if isinstance(x, list) else next(iter(x.values()))


def render(d, text, whole=None, log=None):
    """Every drawing marker in `text` as HTML. `whole` = the post's full source, to see what the text already says."""
    d = pathlib.Path(d); whole = whole or text
    specs = {s["name"]: s for s in load(d, "infographics.json")}; strips = {s["id"]: s for s in load(d, "strips.json")}
    note = log.append if log is not None else (lambda *_: None)

    def fig(m):
        name, cap = m.group(1), m.group(2) or ""
        f = d / "src" / f"fig-{name}.html"
        if f.exists():
            note(f"{name}: hand-written"); return f.read_text(encoding="utf-8").strip() + "\n"
        if name not in specs:
            raise SystemExit(f"{d.name}: the drawing '{name}' has no text version: write src/fig-{name}.html (a table or list) or remove the marker")
        if covered(figure_text(specs[name]), whole, 0.8):
            note(f"{name}: already in the text"); return ""
        note(f"{name}: {specs[name]['type']} → HTML"); return figure(specs[name], cap)

    def strip(m):
        s = strips.get(m.group(1))
        if not s: return ""
        body = " ".join(f'{p.get("head", "")} {p.get("text", "")}' for p in s["panels"])
        if covered(body, whole, 0.6):
            note(f"strip {m.group(1)}: already in the text"); return ""
        note(f"strip {m.group(1)}: list")
        title = re.sub(r"\s*[—-]\s*in real life\s*$", "", html.unescape(s.get("title", "")))
        return (f'{H3}{esc(title)}</h3>\n<ul>\n' + "".join(f'<li style="margin-bottom:.35em;"><strong>{esc(p.get("head", "")).rstrip(".:")}:</strong> {esc(p.get("text", ""))}</li>\n' for p in s["panels"]) + "</ul>\n")

    def host(m):
        lines = [html.escape(html.unescape(x.strip()), quote=False) for x in m.group(2).split("|") if x.strip()]
        return ('<div class="vp-short" style="background:#F7F5F0;border-left:5px solid #1E8E5A;border-radius:0 10px 10px 0;padding:14px 18px;margin:1em 0 1.4em;font-size:18px;line-height:1.5;color:#1B2A41;">'
                + "<br>".join(f"<strong>{l}</strong>" if i == 0 else l for i, l in enumerate(lines)) + "</div>\n")
    text = re.sub(r"<!--SVG:([a-z0-9\-]+)(?:\|(.*?))?-->\n?", fig, text, flags=re.S)
    def lone(m):   # a heading that held only a strip goes with it
        out = strip(re.match(r"<!--STRIP:([a-z0-9\-]+)(?:\|(.*?))?-->", m.group(2), re.S)); return m.group(1) + out if out else ""
    text = re.sub(r"(<h([23])[^>]*>(?:(?!</h).)*</h\2>\s*)(<!--STRIP:[^>]*?-->\n?)(?=\s*(?:<h[23]|$))", lambda m: lone(re.match(r"(.*?)(<!--STRIP:.*)", m.group(0), re.S)), text, flags=re.S)
    text = re.sub(r"<!--STRIP:([a-z0-9\-]+)(?:\|(.*?))?-->\n?", strip, text, flags=re.S)
    text = re.sub(r"<!--HOST:([a-z]+)\|(.*?)-->\n?", host, text, flags=re.S)
    return re.sub(r"<!--TOON:[a-z0-9\-]+-->\n?", "", text)


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:]:
        d = pathlib.Path(a); src = [p.read_text(encoding="utf-8") for p in sorted((d / "src").glob("0[0-9]-*.html"))]; log = []
        for t in src: render(d, t, "\n".join(src), log)
        print(d.name, "|", " · ".join(log))
