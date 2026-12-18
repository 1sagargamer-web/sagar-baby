"""Daily trend research for the owner's niche (funny / triggered / fukra / reaction / challenge style, India, Hindi).

Real data from the YouTube Data API (no scraping). Writes a markdown report to daily/research/YYYY-MM-DD.md.
Usage: python3 scripts/yt_research.py [--days 14] [--per 15] [--queries "q1" "q2" ...]
Quota: about 100 units per search call, 2 calls per query (Shorts + longer). 12 queries = ~2400 of 10000 daily units.
"""
import argparse, collections, json, re, subprocess, urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

from yt_common import access_token

QUERIES = ["triggered insaan", "fukra insaan", "live insaan", "roast video hindi", "reaction video hindi funny",
           "relatable comedy hindi", "funny vlog hindi", "challenge video hindi", "gaming funny moments hindi",
           "public prank india", "indian family comedy", "college life funny hindi"]
SHORT_MAX = 180  # seconds; YouTube Shorts can be up to 3 min


def dur(iso):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0)
    return h * 3600 + mi * 60 + s


def fmt_n(n):
    return f"{n/1e6:.1f}M" if n >= 1e6 else f"{n/1e3:.0f}K" if n >= 1e4 else f"{n/1e3:.1f}K" if n >= 1e3 else str(n)


def fmt_d(s):
    return f"{s//60}:{s%60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--per", type=int, default=15)
    ap.add_argument("--queries", nargs="*")
    a = ap.parse_args()
    tok = access_token()

    def api(p):
        d = json.loads(subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/" + p, "-H", "Authorization: Bearer " + tok],
                                      capture_output=True, text=True).stdout)
        if "error" in d:
            print("API error:", json.dumps(d["error"])[:200])
        return d

    now = datetime.now(timezone.utc)
    since = (now - timedelta(days=a.days)).strftime("%Y-%m-%dT00:00:00Z")
    found = {}  # video id -> first query that found it
    for q in a.queries or QUERIES:
        for dtype in ("short", "medium"):
            d = api(f"search?part=id&type=video&videoDuration={dtype}&regionCode=IN&relevanceLanguage=hi&order=viewCount"
                    f"&maxResults={a.per}&publishedAfter={since}&q=" + urllib.parse.quote(q))
            for it in d.get("items", []):
                found.setdefault(it["id"]["videoId"], q)
    ids = list(found)
    vids = []
    for i in range(0, len(ids), 50):
        vids += api("videos?part=snippet,statistics,contentDetails&id=" + ",".join(ids[i:i + 50])).get("items", [])
    chans = {}
    cids = list({v["snippet"]["channelId"] for v in vids})
    for i in range(0, len(cids), 50):
        for c in api("channels?part=statistics&id=" + ",".join(cids[i:i + 50])).get("items", []):
            st = c["statistics"]
            chans[c["id"]] = None if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0))

    rows = []
    for v in vids:
        s, st = v["snippet"], v["statistics"]
        pub = datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00"))
        age = max((now - pub).total_seconds() / 86400, 0.5)
        views = int(st.get("viewCount", 0))
        subs = chans.get(s["channelId"])
        secs = dur(v["contentDetails"]["duration"])
        rows.append(dict(id=v["id"], title=re.split(r"\s*#", s["title"])[0].strip() or s["title"], ch=s["channelTitle"], subs=subs,
                         views=views, likes=int(st.get("likeCount", 0)), age=age, vpd=views / age, secs=secs, short=secs <= SHORT_MAX,
                         q=found[v["id"]], tags=re.findall(r"#\w+", s["title"] + " " + s.get("description", "")[:300]),
                         ratio=(views / subs) if subs else None))

    def table(rs, n=10):
        out = ["| # | Title | Channel (subs) | Views | Views/day | Length | Link |", "|---|---|---|---|---|---|---|"]
        for k, r in enumerate(rs[:n], 1):
            subs = fmt_n(r["subs"]) if r["subs"] is not None else "hidden"
            out.append(f"| {k} | {r['title'][:70]} | {r['ch'][:24]} ({subs}) | {fmt_n(r['views'])} | {fmt_n(int(r['vpd']))} | {fmt_d(r['secs'])} | youtu.be/{r['id']} |")
        return "\n".join(out)

    by_views = sorted(rows, key=lambda r: -r["views"])
    shorts = [r for r in by_views if r["short"]]
    longs = [r for r in by_views if not r["short"]]
    small = sorted([r for r in rows if r["subs"] is not None and r["subs"] < 100_000 and r["views"] >= 20_000], key=lambda r: -(r["ratio"] or 0))
    big = sorted([r for r in rows if r["subs"] and r["subs"] >= 1_000_000], key=lambda r: -r["vpd"])
    hot = sorted(rows, key=lambda r: -r["vpd"])
    qstat = collections.defaultdict(list)
    for r in rows:
        qstat[r["q"]].append(r["vpd"])
    words = collections.Counter(w.lower() for r in by_views[:60] for w in re.findall(r"[A-Za-z]{4,}", r["title"]))
    tags = collections.Counter(t.lower() for r in by_views[:60] for t in r["tags"])

    trend = []
    for cat, name in (("23", "Comedy"), ("24", "Entertainment"), ("22", "People & Blogs"), ("20", "Gaming")):
        d = api(f"videos?part=snippet,statistics,contentDetails&chart=mostPopular&regionCode=IN&videoCategoryId={cat}&maxResults=8")
        trend.append(f"**{name}**: " + " · ".join(f"{i['snippet']['title'][:45]} ({i['snippet']['channelTitle'][:16]}, {fmt_n(int(i['statistics'].get('viewCount', 0)))})"
                                                for i in d.get("items", [])))

    md = [f"# Trend research {now.strftime('%d %b %Y')} (last {a.days} days, India/Hindi)", f"Videos analysed: {len(rows)}. Data: YouTube Data API.", "",
          "## Hot right now (most views per day)", table(hot, 10), "",
          "## Top SHORTS (<=3 min)", table(shorts, 10), "", "## Top LONG videos", table(longs, 10), "",
          "## Small creators breaking out (<100K subs, views vs subscribers)",
          "| Title | Channel (subs) | Views | Views per sub | Length | Link |", "|---|---|---|---|---|---|"]
    for r in small[:10]:
        md.append(f"| {r['title'][:70]} | {r['ch'][:24]} ({fmt_n(r['subs'])}) | {fmt_n(r['views'])} | {r['ratio']:.0f}x | {fmt_d(r['secs'])} | youtu.be/{r['id']} |")
    md += ["", "## Big creators (1M+ subs) fastest growing recent videos", table(big, 8), "",
           "## Which topic searches perform best (avg views/day of found videos)"]
    for q, v in sorted(qstat.items(), key=lambda kv: -sum(kv[1]) / len(kv[1])):
        md.append(f"- {q}: {fmt_n(int(sum(v) / len(v)))}/day over {len(v)} videos")
    md += ["", "## Common title words (top 60 videos)", ", ".join(f"{w} ({c})" for w, c in words.most_common(20)),
           "", "## Common hashtags", ", ".join(f"{t} ({c})" for t, c in tags.most_common(15)),
           "", "## YouTube India trending (official chart)", *trend, "",
           f"Share of Shorts among the top 60: {sum(1 for r in by_views[:60] if r['short'])}/60."]
    out = Path(__file__).resolve().parents[1] / "daily" / "research" / (now.strftime("%Y-%m-%d") + ".md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md) + "\n")
    print(out)


if __name__ == "__main__":
    main()
