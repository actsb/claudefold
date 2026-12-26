#!/usr/bin/env python3
"""Saturday "Buy or Wait" email (research/readership-growth-2026-12.md, 4.3), built on Saturday as the last step of the
weekly refresh (so that morning's Price Check and Recall Check changes are in it) for the owner to paste into Kit and
schedule for Saturday 9:00 a.m. New York.

  python3 scripts/build_digest.py [YYYY-MM-DD] [--out=DIR]   # the Saturday it goes out (default: the coming Saturday)
Writes daily/digest/<date>.html (email body) and daily/digest/<date>.txt (subject, preview text, checklist, plain text).

What "moved" means: an entry in brand/price-check.json whose verdict or "good" line differs from the file as it stood at
the end of the previous Saturday (git), or an entry added since. Verdict changes come first; the biggest one is the
week's one call, written from that entry's own fields (never the free-text changelog). New recalls are the CPSC links on
brand/pages/recall-check.html that were not on the page a week ago. Guides: daily/queue.json, published in the window.
Toon: shorts/youtube-ids.json. Reader question: daily/reader-questions.md ("## Question" then the answer).

Rules: no Amazon URL, no Amazon name, image, logo or price anywhere (Associates Trademark Guidelines item 3(iv): no Amazon
Marks "in offline material or email"); the guides carry the links and the disclosure. Every link gets UTM tags. The
footer (postal address, unsubscribe) comes from the Kit email template: never put the owner's address in this repo.
"""
import datetime, html, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import site_index

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOG = "https://acts39.blogspot.com"
LAB = {"buy": "BUY NOW", "ok": "FAIR PRICE", "wait": "WAIT"}
RANK = {"buy": 0, "wait": 1, "ok": 2}           # a new "buy" is the most useful call, then a new "wait"
INK, GREEN, GREY = "#1B2A41", "#17734A", "#555"  # #17734A on white is 5.9:1 (the site green #1E8E5A is 4.2:1)
AMAZON_DEVICES = r"\b(echo|kindle|fire tv|alexa|ring|blink|eero|prime)\b"


def utm(u, issue):
    base, _, frag = u.partition("#")                # the query goes before the #anchor, or GA4 never sees it
    return base + ("&" if "?" in base else "?") + f"utm_source=kit&utm_medium=email&utm_campaign=bow-{issue}" + (f"#{frag}" if frag else "")


def git_json(path, before):
    """The file as it stood at the end of `before` (a date), or None when git or the history is missing."""
    try:
        rev = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%H", f"--before={before}T23:59", "--", path],
                             capture_output=True, text=True, check=True).stdout.strip()
        return subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:{path}"], capture_output=True, text=True, check=True).stdout if rev else None
    except (OSError, subprocess.CalledProcessError):
        return None


def first_sentence(s, n=160):
    s = re.split(r"(?<=[.!?])\s+(?=[A-Z$])", s.strip())[0]
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def trim(s, n):
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"


def store_fact(street):
    """The first store price of the entry's 'street' line, e.g. '$69.99 at fanttik.com'."""
    return re.split(r";|\s\(", street)[0].strip()


def plain(s):
    return re.sub(r"\bAmazon\s+", "", s)          # "Amazon Echo Dot Max" -> "Echo Dot Max"


def price_moves(items, old_raw):
    old = {i["key"]: i for i in json.loads(old_raw)["items"]} if old_raw else None
    moves = []
    for i in items:
        p = (old or {}).get(i["key"])
        if old is None:                            # no history: fall back to entries checked this week, buys first
            moves.append((2, i, None)); continue
        if p is None:
            moves.append((3, i, None))
        elif p.get("verdict") != i.get("verdict"):
            moves.append((0, i, p.get("verdict")))
        elif p.get("good") != i.get("good"):          # a new "great" line alone is not news
            moves.append((1, i, p.get("good")))
    return sorted(moves, key=lambda m: (m[0], RANK.get(m[1].get("verdict"), 3), m[1].get("checked", "")[::-1]))


def short_name(n):
    """CPSC titles ("Yucenan Recalls Sonew Hair Dryers Due to Risk of ...") down to the product ("Sonew Hair Dryers")."""
    m = re.search(r"\bRecalls\s+(.+?)(?:\s+Due to\b|;|$)", n)
    return trim(m.group(1) if m else n, 60)


def new_recalls(page, old_page):
    cards = re.findall(r'<b class="n">(.*?)</b><p class="h">(.*?)</p>.*?<p class="m">Recalled ([A-Z][a-z]{2} \d{1,2}, \d{4}).*?'
                       r'<a class="go" href="([^"]+)"', page, re.S)
    seen = set(re.findall(r'<a class="go" href="([^"]+)"', old_page or ""))
    def hazard(h, u):                                # the CPSC title in the URL says it best: "...-Due-to-Risk-of-Burns"
        m = re.search(r"Due-to-(.+?)(?:-Violate|-Sold|$)", u, re.I)
        return m.group(1).replace("-", " ").lower().capitalize() if m else trim(h, 70)
    return [(short_name(html.unescape(n)), hazard(html.unescape(h), u), d, u) for n, h, d, u in cards if old_page is not None and u not in seen]


def main(day, out):
    today = datetime.date.today()
    sat = datetime.date.fromisoformat(day) if day else today + datetime.timedelta((5 - today.weekday()) % 7)
    since = sat - datetime.timedelta(days=7)        # the previous issue's Saturday: the file as it stood that evening is the baseline
    issue = sat.isoformat()
    pc = json.loads((ROOT / "brand" / "price-check.json").read_text(encoding="utf-8"))
    q = json.loads((ROOT / "daily" / "queue.json").read_text(encoding="utf-8"))["queue"]
    ids = json.loads((ROOT / "shorts" / "youtube-ids.json").read_text(encoding="utf-8"))
    posts = site_index.publisher_posts()
    old_raw = git_json("brand/price-check.json", since.isoformat())
    items = pc["items"] if old_raw else [i for i in pc["items"] if i.get("checked") and datetime.date.fromisoformat(i["checked"]) > since]
    allm = price_moves(items, old_raw)
    moves = [m for m in allm if m[0] < 3]                      # verdict and line changes
    added = [m[1] for m in allm if m[0] == 3]                  # entries new on Price Check this week
    rc_page = (ROOT / "brand" / "pages" / "recall-check.html").read_text(encoding="utf-8")
    recalls = new_recalls(rc_page, git_json("brand/pages/recall-check.html", since.isoformat()))
    guides = [e for e in q if e.get("status") == "published" and e.get("url") and e.get("date")
              and since < datetime.date.fromisoformat(e["date"]) <= sat]
    toon = [(k, v) for k, v in ids.items() if k.startswith("ep") and isinstance(v, dict) and v.get("id") and v.get("publish_at")
            and since < datetime.date.fromisoformat(v["publish_at"][:10]) and v["publish_at"] <= f"{sat}T13:00:00Z"]   # public before the 9 a.m. New York send
    toon.sort(key=lambda kv: abs((datetime.date.fromisoformat(kv[1]["publish_at"][:10]) - sat).days))

    def guide(i):
        u = (posts.get(i.get("guide"), {}).get("url") or next((e["url"] for e in q if e.get("key") == i.get("guide") and e.get("url")), None))
        return f'{BLOG}/p/price-check.html#pc-{i["key"]}' if u and re.search(r"amazon", u, re.I) else u  # no Amazon in email, not even a slug

    def pc_anchor(i):
        return f'{BLOG}/p/price-check.html#pc-{i["key"]}'

    def a(u, t, bold=True):
        w = "font-weight:700;" if bold else ""
        return f'<a href="{html.escape(utm(u, issue))}" style="color:{GREEN};{w}">{html.escape(t)}</a>'

    h2 = lambda t: f'<h2 style="font-size:19px;color:{INK};margin:24px 0 6px;">{html.escape(t)}</h2>'
    p = lambda s, extra="": f'<p style="margin:0 0 12px;{extra}">{s}</p>'

    top = moves[0][1] if moves else None
    was = moves[0][2] if moves and moves[0][0] == 0 else None
    n_rc = len(recalls)
    # Subject: the one call + the recall count, at most 60 characters, cut on a word.
    if top:
        verb = ({"buy": "is now a buy", "ok": "is now a fair price", "wait": "is now a wait"} if was else
                {"buy": "is a buy", "ok": "is a fair price", "wait": "is a wait"})[top["verdict"]]
        name, room = re.sub(r"\s*\(.*?\)", "", plain(top["name"])).split(), 60 - len("Buy or wait:  ") - len(verb)
        while len(name) > 2 and len(" ".join(name)) > room:
            name.pop()                                 # "Rubbermaid Brilliance Leak-Proof Containers" -> "Rubbermaid Brilliance"
        subject = f"Buy or wait: {' '.join(name)} {verb}"
    else:
        subject = "Buy or wait: this week's price lines"
    if n_rc and len(subject) + len(f" + {n_rc} recalls") <= 60:
        subject += f" + {n_rc} recall{'s' if n_rc > 1 else ''}"
    subject = trim(subject, 60)
    # Preview text: what the subject does not say (the reason), then what else is inside. Kit allows 150; ~100 shows.
    rest = [f"{len(moves) - 1 + len(added)} more price lines" if len(moves) + len(added) > 1 else "", f"{n_rc} new recalls" if n_rc else "",
            f"{len(guides)} new guides" if guides else ""]
    lead = (f"{store_fact(top['street'])}; our good price is {top['good']}." if top and "$" in store_fact(top["street"])
            else f"Our good price: {top['good']}." if top else "This week's price lines, recalls and new guides.")
    pre = plain(lead) + (" Inside: " + ", ".join(x for x in rest if x) + "." if any(rest) else "")
    pre = pre if len(pre) <= 140 else plain(lead)

    parts = [p(f'Verdict Picks · Saturday Buy or Wait · {sat:%B} {sat.day}, {sat.year}', f"font-size:13px;color:{GREY};")]
    if top:
        g = guide(top) or pc_anchor(top)
        change = f" (was {LAB[was].lower()})" if moves[0][0] == 0 else ""
        parts += [h2("This week's one call"),
                  p(f'<strong>{html.escape(plain(top["name"]))}: {LAB[top["verdict"]]}{change}.</strong> '
                    f'{html.escape(plain(first_sentence(top["why"], 240)))} Our good price: {html.escape(top["good"])}; '
                    f'seen: {html.escape(store_fact(top["street"]))} (checked {datetime.date.fromisoformat(top["checked"]):%b} {datetime.date.fromisoformat(top["checked"]).day}).'),
                  p(f'{a(g, "Why, and which model to get")} · {a(pc_anchor(top), "Its price line", bold=False)}')]
    if len(moves) > 1:
        parts.append(h2("Other price lines that moved"))
        parts.append(f'<ul style="margin:0 0 12px;padding-left:20px;">')
        for _, i, w in moves[1:5]:
            tag = (f"{LAB[i['verdict']]} (was {LAB[w].lower()})" if _ == 0 else
                   f"{LAB[i['verdict']]}, our line moved to {html.escape(i['good'])} (was {html.escape(w)})" if _ == 1 and w else LAB[i["verdict"]])
            parts.append(f'<li style="margin-bottom:6px;"><strong>{html.escape(plain(i["name"]))}</strong>: {tag}. '
                         f'{"" if _ == 1 else "Good price " + html.escape(i["good"]) + ". "}{"Seen: " + html.escape(store_fact(i["street"])) + ". " if "$" in store_fact(i["street"]) else ""}'
                         f'{a(guide(i) or pc_anchor(i), "Guide", bold=False)}</li>')
        if len(moves) > 5:
            parts.append(f'<li>{len(moves) - 5} more on {a(BLOG + "/p/price-check.html", "Price Check", bold=False)}</li>')
        parts.append("</ul>")
    if added:
        gs = sorted({posts.get(i.get("guide"), {}).get("title", "").split(":")[0] for i in added} - {""})
        gs = [g for g in gs if not re.search(r"amazon", g, re.I)]
        parts.append(p(f'New on Price Check: {len(added)} models with our buy-or-wait lines'
                       + (f' (from {html.escape(", ".join(gs[:3]))}{" and more" if len(gs) > 3 else ""})' if gs else "") + '. '
                       + a(BLOG + "/p/price-check.html", "See them all", bold=False)))
    parts.append(h2("New recalls in things we cover" if recalls else "Recalls"))
    if recalls:
        parts.append('<ul style="margin:0 0 12px;padding-left:20px;">')
        parts += [f'<li style="margin-bottom:6px;"><strong>{html.escape(n)}</strong> (recalled {d}): {html.escape(trim(h, 80))}. '
                  f'<a href="{html.escape(u)}" style="color:{GREEN};">CPSC notice</a></li>' for n, h, d, u in recalls[:4]]
        parts.append("</ul>")
    parts.append(p(f'{"None this week in our categories. " if not recalls else ""}Check the model number on the label, not the brand on the box: '
                   f'{a(BLOG + "/p/recall-check.html", "search Recall Check")}.'))
    if guides:
        parts.append(h2("New guides this week"))
        parts.append('<ul style="margin:0 0 12px;padding-left:20px;">')
        parts += [f'<li style="margin-bottom:6px;">{a(e["url"], plain(e["title"]))}</li>' for e in guides[:4]]
        parts.append("</ul>")
    if toon:
        k, v = toon[0]
        parts += [h2("Grandma June this week"),
                  p(f'Verdict Picks Toon, episode {k[2:]}: {html.escape(v.get("title", "").rstrip(".?!"))}. {a("https://youtube.com/shorts/" + v["id"], "Watch (1 min)")}')]
    rq = ROOT / "daily" / "reader-questions.md"
    if rq.exists():
        m = re.search(r"^## (.+?)\n\n(.+?)(?:\n## |\Z)", rq.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            parts += [h2("Reader question"), p(f"<strong>{html.escape(m.group(1))}</strong>"), p(html.escape(m.group(2).strip()))]
    parts += [p("<strong>About to buy something?</strong> Hit reply and tell us what and why. We answer one question each Saturday "
                "(first name only, with your permission)."),
              f'<hr style="border:0;border-top:1px solid #ddd;margin:20px 0 12px;">',
              p("You get this because you signed up at acts39.blogspot.com. This email has no affiliate links. Our guides do, "
                "and each guide says so where the links are.", f"font-size:12px;color:{GREY};")]
    body = "\n".join(parts)

    if re.search(r"amazon\.|amzn\.|\bamazon\b", body, re.I):
        sys.exit("digest names or links Amazon: remove it (Trademark Guidelines 3(iv))")
    warn = sorted(set(m.lower() for m in re.findall(AMAZON_DEVICES, re.sub(r"<[^>]+>", " ", body), re.I)))
    text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(p|li|h2)>|<hr[^>]*>", "\n", body)))
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    words = len(text.split())
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{sat}.html").write_text(body + "\n", encoding="utf-8")
    check = ["Kit: new broadcast, paste the HTML in the HTML block, subject and preview text from above.",
             "Kit preview: the footer shows the postal address and the Unsubscribe link (template {{ address }} and {{ unsubscribe_url }}).",
             "Send a test to yourself; click every link once.", "Schedule Saturday 9:00 a.m. America/New_York."]
    if warn:
        check.insert(0, f"Amazon device names in the body ({', '.join(warn)}): keep only if needed to name the model.")
    if words > 400:
        check.insert(0, f"{words} words: over the 400-word target; cut the list, not the one call.")
    (out / f"{sat}.txt").write_text(f"Subject: {subject}\nPreview text: {pre}\n\nBefore you schedule:\n" + "".join(f"- {c}\n" for c in check)
                                    + f"\n---\n\n{text}\n", encoding="utf-8")
    print(f"{out / f'{sat}.html'}  subject: {subject!r} ({len(subject)} ch)  preview: {len(pre)} ch  {words} words  "
          f"({len(moves)} moved, {n_rc} recalls, {len(guides)} guides, {len(toon)} Toon){'  history: none, fell back to checked dates' if not old_raw else ''}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--out")]
    out = next((pathlib.Path(a.split("=", 1)[1]) for a in sys.argv[1:] if a.startswith("--out=")), ROOT / "daily" / "digest")
    main(args[0] if args else None, out)
