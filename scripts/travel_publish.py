#!/usr/bin/env python3
"""Schedule the travel posts (brand/travel-posts.json) on Verdict Picks through the Blogger API.

  python scripts/travel_publish.py --status            # what Blogger has for each post: status, time, address
  python scripts/travel_publish.py --schedule [slug]   # create the post as a draft and schedule it (skips a post already scheduled or live)
  python scripts/travel_publish.py --update [slug]     # send the current post.html to a post already scheduled or live (time and address stay)
  python scripts/travel_publish.py --library           # the draft whose editor receives the photos (never published)

Kept apart from publish_blogger.py: the daily routine matches posts by title in its own list and never sees these.
Post IDs, addresses and times are written back to brand/travel-posts.json. Credentials: environment variables only.
"""
import datetime, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent; BLOG = "9072207571822466986"; API = f"https://www.googleapis.com/blogger/v3/blogs/{BLOG}"
MAN = ROOT / "brand" / "travel-posts.json"; TOK = None

def call(method, path, body=None, params=None):
    global TOK
    if TOK is None:
        d = urllib.parse.urlencode({"client_id": os.environ["BLOGGER_CLIENT_ID"], "client_secret": os.environ["BLOGGER_CLIENT_SECRET"], "refresh_token": os.environ["BLOGGER_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
        TOK = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d, timeout=60))["access_token"]
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None, headers={"Authorization": f"Bearer {TOK}", "Content-Type": "application/json; charset=UTF-8"})
    for i in range(4):
        try: r = urllib.request.urlopen(req, timeout=120).read(); return json.loads(r) if r else {}
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and i < 3: time.sleep(15 * (i + 1)); continue
            raise SystemExit(f"{method} {path}: HTTP {e.code} {e.read().decode()[:300]}")

def load(): return json.loads(MAN.read_text(encoding="utf-8"))
def save(m): MAN.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
def same(a, b): f = datetime.datetime.fromisoformat; return f(a.replace("Z", "+00:00")) == f(b.replace("Z", "+00:00"))
def listing():
    out = {}
    for st in ("live", "scheduled", "draft"):
        tok = None
        while True:
            p = {"status": st, "fetchBodies": "false", "maxResults": 100, "view": "ADMIN"}
            if tok: p["pageToken"] = tok
            r = call("GET", "/posts", params=p)
            for x in r.get("items", []): out[x["id"]] = x
            tok = r.get("nextPageToken")
            if not tok: break
    return out

def main(a):
    m = load(); only = [x for x in a if not x.startswith("--")]; have = listing(); titles = {x["title"]: x for x in have.values()}
    if "--library" in a:
        t = "Travel photo library (keep as draft)"; x = titles.get(t) or call("POST", "/posts", {"kind": "blogger#post", "title": t, "content": "<p>Photos for the travel posts. Keep as a draft.</p>"}, {"isDraft": "true"})
        m["library_post"] = x["id"]; save(m); print("library draft", x["id"]); return
    for p in m["posts"]:
        if only and p["slug"] not in only: continue
        x = have.get(p.get("id")) or titles.get(p["title"])
        if "--status" in a or not a:
            print(f"{p['n']:2} {x['status'] if x else 'NONE':9} {x.get('published','') if x else '':26} {x.get('url','') if x else '':90} {p['title']}"); continue
        f = ROOT / "posts" / p["slug"] / "post.html"; body = {"kind": "blogger#post", "title": p["title"], "labels": m["labels"] + [p["label"]] if p.get("label") else m["labels"], "content": f.read_text(encoding="utf-8")}
        if "file://" in body["content"]: raise SystemExit(f"{p['slug']}: preview build, run travel_post.py first")
        if "--update" in a:
            if not x: print(p["slug"], "not on the blog yet"); continue
            r = call("PATCH", f"/posts/{x['id']}", body); print("updated", r.get("status"), r.get("published"), p["slug"]); time.sleep(3); continue
        if x and x["status"] in ("SCHEDULED", "LIVE"): print("already", x["status"], p["slug"]); continue
        if not x: x = call("POST", "/posts", body, {"isDraft": "true"})
        else: call("PATCH", f"/posts/{x['id']}", body)
        p["id"] = x["id"]; save(m); time.sleep(2)
        r = call("POST", f"/posts/{x['id']}/publish", params={"publishDate": p["publish"]}); ok = r.get("status") == "SCHEDULED" and same(r["published"], p["publish"])
        p["url"] = r.get("url", ""); p["status"] = r.get("status"); save(m); print("OK " if ok else "CHECK", r.get("status"), r.get("published"), r.get("url"), p["slug"]); time.sleep(4)

if __name__ == "__main__":
    if not sys.argv[1:]: sys.exit(__doc__)
    main(sys.argv[1:])
