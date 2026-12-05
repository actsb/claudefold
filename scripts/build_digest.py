#!/usr/bin/env python3
"""Saturday "Buy or Wait" email (research/readership-growth-2026-12.md, 4.3), built Friday from repo data for the owner to
paste into Kit and schedule for Saturday 9:00 a.m. New York.

  python3 scripts/build_digest.py [YYYY-MM-DD]   # the Saturday it goes out (default: the coming Saturday)
Writes daily/digest/<date>.html (email body) and daily/digest/<date>.txt (subject, preheader, plain text).

Sources: brand/price-check.json (items checked in the last 7 days and the newest changelog line), daily/queue.json
(guides published in the last 7 days), shorts/youtube-ids.json (Toon episodes going public this week),
daily/reader-questions.md (optional, "## Q" / answer blocks).
Rules: no Amazon URL, image, logo or price anywhere (Amazon's trademark rules bar its name and links in email
contexts we do not control; the guides carry the links). Every link gets UTM tags. The build fails on any amazon/amzn URL.
"""
import datetime, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOG = "https://acts39.blogspot.com"

def utm(u, issue): return u + ("&" if "?" in u else "?") + f"utm_source=kit&utm_medium=email&utm_campaign=bow-{issue}"

def main(day):
    sat = datetime.date.fromisoformat(day) if day else datetime.date.today() + datetime.timedelta((5 - datetime.date.today().weekday()) % 7)
    since = sat - datetime.timedelta(days=8)
    pc = json.loads((ROOT / "brand" / "price-check.json").read_text(encoding="utf-8"))
    q = json.loads((ROOT / "daily" / "queue.json").read_text(encoding="utf-8"))["queue"]
    ids = json.loads((ROOT / "shorts" / "youtube-ids.json").read_text(encoding="utf-8"))
    moved = [i for i in pc["items"] if i.get("checked") and datetime.date.fromisoformat(i["checked"]) > since][:5]
    guides = [e for e in q if e.get("status") == "published" and e.get("url") and e.get("date") and datetime.date.fromisoformat(e["date"]) > since]
    guide_url = {e["key"]: e.get("url") for e in q}
    toon = [(k, v) for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict) and v.get("id") and v.get("publish_at")
            and since < datetime.date.fromisoformat(v["publish_at"][:10]) <= sat]
    call = (pc.get("changelog") or [""])[0]
    lab = {"buy": "BUY", "ok": "OK", "wait": "WAIT"}
    top = next((i for i in moved if i.get("verdict") == "buy"), moved[0] if moved else None)
    subject = (f"Buy or wait: {top['name']} is a {lab.get(top['verdict'], '').lower()}" if top else "Buy or wait: this week's price lines")[:60]
    pre = f"{top['name']}: {top['why'][:90]}" if top else "This week's price lines, recalls and new guides."
    L = lambda u, t: f'<a href="{html.escape(utm(u, sat.isoformat()))}" style="color:#1E8E5A;font-weight:700;">{html.escape(t)}</a>'
    parts = [f'<p style="font-size:13px;color:#666;">Verdict Picks · Buy or Wait · {sat:%B %-d, %Y}</p>',
             '<h2 style="color:#1B2A41;">This week\'s one call</h2>', f'<p>{html.escape(call)}</p>',
             f'<p>{L(BLOG + "/p/price-check.html", "Every price line on Price Check")}</p>']
    if moved:
        parts.append('<h2 style="color:#1B2A41;">Price lines that moved</h2><ul>')
        for i in moved:
            g = guide_url.get(i.get("guide")) or BLOG + "/p/price-check.html"
            parts.append(f'<li><strong>{html.escape(i["name"])}</strong>: {lab.get(i.get("verdict"), "")}. Good price: {html.escape(i.get("good", ""))}. '
                         f'{html.escape(i.get("street", ""))} (checked {i["checked"]}). {L(g, "The guide")}</li>')
        parts.append("</ul>")
    parts += ['<h2 style="color:#1B2A41;">Recalls</h2>', f'<p>Check the model number on the bottom, not the brand on top. {L(BLOG + "/p/recall-check.html", "Search Recall Check")}</p>']
    if guides:
        parts.append('<h2 style="color:#1B2A41;">New this week</h2><ul>')
        parts += [f'<li>{L(e["url"], e["title"])}</li>' for e in guides[:5]]
        parts.append("</ul>")
    if toon:
        k, v = toon[0]
        parts += ['<h2 style="color:#1B2A41;">Grandma June this week</h2>',
                  f'<p>Verdict Picks Toon, episode {k[2:]}: {html.escape(v.get("title", ""))}. {L("https://youtube.com/shorts/" + v["id"], "Watch the 1-minute story")}</p>']
    rq = ROOT / "daily" / "reader-questions.md"
    if rq.exists():
        m = re.search(r"^## (.+?)\n\n(.+?)(?:\n## |\Z)", rq.read_text(encoding="utf-8"), re.S | re.M)
        if m: parts += ['<h2 style="color:#1B2A41;">Reader question</h2>', f"<p><strong>{html.escape(m.group(1))}</strong></p><p>{html.escape(m.group(2).strip())}</p>"]
    parts += ['<p>Hit reply and ask us anything about something you\'re about to buy. We answer one reader question each Saturday (first name only, with permission).</p>',
              '<hr><p style="font-size:12px;color:#666;">You\'re getting this because you signed up at acts39.blogspot.com. This email has no affiliate links. '
              'Our guides do, and they\'re marked: as an Amazon Associate we earn from qualifying purchases.</p>']
    body = "\n".join(parts)
    if re.search(r"amazon\.|amzn\.", body, re.I): sys.exit("digest contains an Amazon URL: remove it")
    out = ROOT / "daily" / "digest"; out.mkdir(parents=True, exist_ok=True)
    (out / f"{sat}.html").write_text(body + "\n", encoding="utf-8")
    text = re.sub(r"<[^>]+>", "", re.sub(r"</(p|li|h2)>", "\n", body))
    (out / f"{sat}.txt").write_text(f"Subject: {subject}\nPreheader: {pre}\n\n{html.unescape(text)}", encoding="utf-8")
    print(f"daily/digest/{sat}.html  subject: {subject!r}  ({len(moved)} price lines, {len(guides)} guides, {len(toon)} Toon)")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
