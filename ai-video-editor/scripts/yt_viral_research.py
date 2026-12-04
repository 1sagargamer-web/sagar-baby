"""What is going viral right now in a niche? Public YouTube data only (titles, tags, length, views, channel size).

Usage:
    python3 scripts/yt_viral_research.py --channel uth-ja-sagar [--days 30] [--out research/2026-12-04.json] \
        "motivational story hindi shorts" "moral story hindi" ...
    (no queries = a default set across story / motivation / facts / mythology / comedy / education)

For every query it runs a YouTube search (Shorts length, India, newest 30 days, sorted by views), then loads stats and
channel sizes. It prints:
  1. the top videos by views,
  2. the OUTLIERS: big views from SMALL channels (views / subscribers), the best signal of a repeatable format,
  3. patterns: median length, title length, emoji, hashtags, description and tags,
  4. which query (category) produces the biggest numbers.
Quota: each query costs 100 units (search) + ~3 units. 12 queries = about 1,250 units. Do not run it more than once a day.
It never copies anything: it only reads what is public. Use it to learn formats, not to reuse titles, pictures or stories.
"""
import argparse
import json
import re
import statistics as st
import subprocess
import urllib.parse
from datetime import datetime, timedelta, timezone

from yt_common import access_token

DEFAULT = [
    "motivational story hindi shorts", "emotional story hindi shorts", "moral story hindi shorts",
    "success story hindi shorts", "life lesson hindi shorts", "krishna motivation hindi shorts",
    "interesting facts hindi shorts", "psychology facts hindi shorts", "history story hindi shorts",
    "relatable family story hindi shorts", "kahani hindi shorts animation", "gyan ki baatein hindi shorts",
]
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")
HASH = re.compile(r"#\w+")


def api(tok, path):
    out = subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/" + path, "-H", "Authorization: Bearer " + tok],
                         capture_output=True, text=True).stdout
    return json.loads(out)


def secs(iso):
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0) if m else 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("queries", nargs="*")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--out")
    ap.add_argument("--top", type=int, default=25)
    a = ap.parse_args()
    queries = a.queries or DEFAULT
    tok = access_token()
    since = (datetime.now(timezone.utc) - timedelta(days=a.days)).strftime("%Y-%m-%dT00:00:00Z")
    found = {}  # id -> {query}
    for q in queries:
        d = api(tok, "search?part=id&type=video&videoDuration=short&regionCode=IN&relevanceLanguage=hi&order=viewCount"
                     f"&maxResults=25&publishedAfter={since}&q={urllib.parse.quote(q)}")
        if "items" not in d:
            print("search failed for", q, json.dumps(d.get("error", d))[:150])
            continue
        for i in d["items"]:
            found.setdefault(i["id"]["videoId"], q)
    ids = list(found)
    rows = []
    for k in range(0, len(ids), 50):
        d = api(tok, "videos?part=snippet,statistics,contentDetails&id=" + ",".join(ids[k:k + 50]))
        for v in d.get("items", []):
            sn, stt = v["snippet"], v["statistics"]
            rows.append({"id": v["id"], "query": found[v["id"]], "title": sn["title"], "channel": sn["channelTitle"],
                         "channelId": sn["channelId"], "published": sn["publishedAt"][:10], "tags": sn.get("tags", []),
                         "desc": sn.get("description", ""), "views": int(stt.get("viewCount", 0)),
                         "likes": int(stt.get("likeCount", 0)), "comments": int(stt.get("commentCount", 0)),
                         "secs": secs(v["contentDetails"]["duration"])})
    subs = {}
    cids = list({r["channelId"] for r in rows})
    for k in range(0, len(cids), 50):
        for c in api(tok, "channels?part=statistics&id=" + ",".join(cids[k:k + 50])).get("items", []):
            s = c["statistics"]
            subs[c["id"]] = None if s.get("hiddenSubscriberCount") else int(s.get("subscriberCount", 0))
    now = datetime.now(timezone.utc)
    for r in rows:
        r["subs"] = subs.get(r["channelId"])
        age = max(1, (now - datetime.fromisoformat(r["published"] + "T00:00:00+00:00")).days)
        r["per_day"] = round(r["views"] / age)
        r["ratio"] = round(r["views"] / max(r["subs"], 100), 1) if r["subs"] is not None else None
    rows = [r for r in rows if 0 < r["secs"] <= 90]  # real Shorts length
    if a.out:
        with open(a.out, "w") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)

    def line(r):
        return (f"{r['views'] / 1e6:6.2f}M | {r['secs']:>2}s | subs {('%.0fK' % (r['subs'] / 1e3)) if r['subs'] is not None else 'hid':>6} | "
                f"x{r['ratio'] if r['ratio'] is not None else '-':>6} | {r['title'][:68]}  [{r['query'][:18]}]")

    print(f"{len(rows)} Shorts (<=90 s) from {len(queries)} queries, last {a.days} days, India\n")
    print("== TOP BY VIEWS")
    for r in sorted(rows, key=lambda r: -r["views"])[:a.top]:
        print(line(r))
    print("\n== OUTLIERS: small channel (<50K subs), big views, ratio = views / max(subs, 100)")
    small = [r for r in rows if r["subs"] is not None and r["subs"] < 50000 and r["views"] > 20000]
    for r in sorted(small, key=lambda r: -r["ratio"])[:a.top]:
        print(line(r))
    top = sorted(rows, key=lambda r: -r["views"])[:max(10, len(rows) // 4)]
    print(f"\n== PATTERNS of the top {len(top)} by views")
    print(f"length median {st.median(r['secs'] for r in top)} s (p25 {sorted(r['secs'] for r in top)[len(top) // 4]}, p75 {sorted(r['secs'] for r in top)[3 * len(top) // 4]})")
    vt = lambda r: re.split(r"\s*#", r["title"])[0].strip()
    print(f"visible title median {st.median(len(vt(r)) for r in top)} chars / {st.median(len(vt(r).split()) for r in top)} words; "
          f"emoji median {st.median(len(EMOJI.findall(r['title'])) for r in top)}; hashtags in title median {st.median(len(HASH.findall(r['title'])) for r in top)}")
    print(f"description median {st.median(len(r['desc']) for r in top)} chars; with hashtags {sum(1 for r in top if HASH.search(r['desc']))}/{len(top)}; "
          f"tags median {st.median(len(r['tags']) for r in top)}")
    print(f"title ends with '?': {sum(1 for r in top if vt(r).rstrip().endswith(('?', '？')))}/{len(top)}; "
          f"has a number: {sum(1 for r in top if re.search(r'\d', vt(r)))}/{len(top)}; Devanagari titles: {sum(1 for r in top if re.search(r'[ऀ-ॿ]', vt(r)))}/{len(top)}")
    print(f"likes/views median {st.median(r['likes'] / max(r['views'], 1) for r in top) * 100:.1f}%; comments/views median {st.median(r['comments'] / max(r['views'], 1) for r in top) * 100:.2f}%")
    words = {}
    for r in top:
        for w in re.findall(r"[A-Za-zऀ-ॿ]{3,}", vt(r).lower()):
            words[w] = words.get(w, 0) + 1
    print("common title words:", ", ".join(f"{w}({n})" for w, n in sorted(words.items(), key=lambda x: -x[1])[:25]))
    print("\n== BEST QUERY (category) by median views of its videos")
    for q in queries:
        vs = [r["views"] for r in rows if r["query"] == q]
        if vs:
            print(f"{st.median(vs) / 1e3:8.0f}K median | max {max(vs) / 1e6:5.2f}M | n={len(vs):>2} | {q}")


if __name__ == "__main__":
    main()
