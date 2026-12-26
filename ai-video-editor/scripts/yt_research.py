"""Daily trend research for the owner's niche (FACELESS content that Claude can make 100% alone with AI: mystery, history, facts, stories, etc.).
Real numbers from the YouTube Data API. Works in two steps so research can run all day and the report is ready at 8 AM:

  python3 scripts/yt_research.py collect --set N     # N = 0..4, each set searches different topics and deep-dives channels
  python3 scripts/yt_research.py report [--mark]     # builds the SHORT report daily/research/<date>.md and prints IDS for proof cards

Window is the last 15 days (--days). The pool lives in daily/research/pool.json. A creator already shown in the last 7 days
is skipped (featured.json, updated by report --mark), so every day shows different creators.
For every channel we also read its own last-15-day uploads to get the channel's AVERAGE views per video.
Quota: a collect run is roughly 1500-2500 units of the 10000 daily units.
"""
import argparse, json, re, subprocess, urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

from yt_common import access_token

ROOT = Path(__file__).resolve().parents[1] / "daily" / "research"
POOL, FEAT = ROOT / "pool.json", ROOT / "featured.json"
IST = timezone(timedelta(hours=5, minutes=30))
SETS = [  # FACELESS / fully AI-makeable niches only (no human on camera, no owner involvement). "en:" = worldwide English
    ["history mystery hindi", "rahasya kahani hindi", "duniya ke rahasya", "unsolved mystery hindi", "ancient history facts hindi"],
    ["amazing facts hindi", "psychology facts hindi", "space facts hindi", "science facts hindi shorts", "human body facts hindi"],
    ["horror story hindi", "bhoot ki kahani hindi", "true crime hindi", "kahani hindi animation", "moral story hindi ai"],
    ["en:history mystery documentary ai narration", "en:untold history shorts", "en:ancient civilization mystery", "en:true crime story animated", "en:facts shorts faceless"],
    ["motivational story hindi", "sacchi kahani hindi", "dharmik kahani hindi", "pauranik katha hindi", "raja ki kahani hindi"],
]
SHORT_MAX = 180
tok = None


def api(p):
    global tok
    tok = tok or access_token()
    d = json.loads(subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/" + p, "-H", "Authorization: Bearer " + tok],
                                  capture_output=True, text=True).stdout)
    if "error" in d:
        print("API error:", json.dumps(d["error"])[:160])
    return d


def dur(iso):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0)
    return h * 3600 + mi * 60 + s


def fmt(n):
    n = int(n)
    return f"{n/1e7:.1f} Cr" if n >= 1e7 else f"{n/1e5:.1f} L" if n >= 1e5 else f"{n/1e3:.0f}K" if n >= 1e3 else str(n)


def load(p, default):
    return json.loads(p.read_text()) if p.exists() else default


def fetch_videos(ids):
    out = []
    for i in range(0, len(ids), 50):
        out += api("videos?part=snippet,statistics,contentDetails&id=" + ",".join(ids[i:i + 50])).get("items", [])
    return out


def rec(v):
    s, st = v["snippet"], v.get("statistics", {})
    secs = dur(v.get("contentDetails", {}).get("duration") or "PT0S")
    return dict(id=v["id"], title=re.split(r"\s*#", s["title"])[0].strip() or s["title"], cid=s["channelId"], ch=s["channelTitle"].replace("|", "/"), cat=s.get("categoryId"),
                pub=s["publishedAt"], views=int(st.get("viewCount", 0)), secs=secs, short=secs <= SHORT_MAX)


def cutoff(days):
    return (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%dT00:00:00Z")


def collect(a):
    pool = load(POOL, {"videos": {}, "channels": {}})
    qs = a.queries or SETS[a.set % len(SETS)]
    since = cutoff(a.days)
    ids, en_ids = [], set()
    for q in qs:
        for dt in ("short", "medium"):
            en = q.startswith("en:")
            loc = "" if en else "&regionCode=IN&relevanceLanguage=hi"
            d = api(f"search?part=id&type=video&videoDuration={dt}{loc}&order=viewCount&maxResults=15"
                    f"&publishedAfter={since}&q=" + urllib.parse.quote(q[3:] if en else q))
            ids += [i["id"]["videoId"] for i in d.get("items", [])]
            if en:
                en_ids.update(i["id"]["videoId"] for i in d.get("items", []))
    new = [v for v in fetch_videos(list(dict.fromkeys(ids)))]
    for v in new:
        pool["videos"][v["id"]] = rec(v)
        if v["id"] in en_ids:
            pool["videos"][v["id"]]["en"] = True
    # channel stats + deep dive: the channel's own last uploads give its average views per video
    cids = list({pool["videos"][v["id"]]["cid"] for v in new})
    cids += [c for c, ch in pool["channels"].items() if "country" not in ch and c not in cids]  # backfill older entries
    cids += [v["cid"] for v in pool["videos"].values() if v["cid"] not in pool["channels"] and v["cid"] not in cids]
    today = datetime.now(IST).strftime("%Y-%m-%d")
    todo = [c for c in cids if pool["channels"].get(c, {}).get("day") != today][: a.channels]
    for i in range(0, len(todo), 50):
        for c in api("channels?part=snippet,statistics&id=" + ",".join(todo[i:i + 50])).get("items", []):
            st = c["statistics"]
            pool["channels"][c["id"]] = dict(title=c["snippet"]["title"], country=c["snippet"].get("country"), subs=None if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0)))
    for c in todo:
        items = api(f"playlistItems?part=contentDetails&maxResults=30&playlistId=UU{c[2:]}").get("items", [])
        recent = [it["contentDetails"]["videoId"] for it in items if it["contentDetails"].get("videoPublishedAt", "") >= since]
        vs = [rec(v) for v in fetch_videos(recent)] if recent else []
        for r in vs:
            pool["videos"].setdefault(r["id"], r)
        ch = pool["channels"].setdefault(c, {})
        ch["n"] = len(vs)
        ch["avg"] = int(sum(r["views"] for r in vs) / len(vs)) if vs else None
        ch["day"] = today
    ROOT.mkdir(parents=True, exist_ok=True)
    POOL.write_text(json.dumps(pool, ensure_ascii=False))
    print(f"set {a.set}: pool now {len(pool['videos'])} videos, {len(pool['channels'])} channels")


def report(a):
    pool = load(POOL, {"videos": {}, "channels": {}})
    feat = load(FEAT, {})
    now = datetime.now(timezone.utc)
    since = cutoff(a.days)
    vids = [v for v in pool["videos"].values() if v["pub"] >= since]
    fresh = {v["id"]: v for v in fetch_videos([v["id"] for v in vids])}  # refresh views
    rows = []
    for v in vids:
        if v["id"] not in fresh:
            continue
        v["views"] = int(fresh[v["id"]]["statistics"].get("viewCount", 0))
        ch = pool["channels"].get(v["cid"], {})
        avg, subs = ch.get("avg"), ch.get("subs")
        if v.get("cat") == "10" or (not v.get("en") and ch.get("country") not in ("IN", None)):
            continue  # music videos and non-Indian channels are not our niche
        if feat.get(v["cid"], "0000") >= (now - timedelta(days=7)).strftime("%Y-%m-%d"):
            continue  # shown in the last 7 days: pick other creators
        rows.append(dict(v, subs=subs, avg=avg, x=(v["views"] / avg) if avg and ch.get("n", 0) >= 3 else None))

    def best_per_creator(rs, key, n):
        seen, out = set(), []
        for r in sorted(rs, key=key):
            if r["cid"] not in seen:
                seen.add(r["cid"]); out.append(r)
            if len(out) == n:
                break
        return out

    small = best_per_creator([r for r in rows if r["subs"] is not None and r["subs"] < 200_000 and r["views"] >= 100_000 and (r["x"] or 0) >= 2],
                             lambda r: -(r["x"] or 0), 5)
    big = best_per_creator([r for r in rows if r["subs"] and r["subs"] >= 200_000 and (r["x"] or 0) >= 1.5], lambda r: -r["views"], 5)
    sel = small + big

    def line(r):
        age = int((now - datetime.fromisoformat(r["pub"].replace("Z", "+00:00"))).total_seconds() // 86400)
        return (f"| {r['title'][:48].replace('|', '/')} | {r['ch'][:20]} | {fmt(r['subs']) if r['subs'] is not None else '-'} | {fmt(r['views'])} | "
                f"{fmt(r['avg']) if r['avg'] else '-'} | {r['x']:.1f}x | {'Short' if r['short'] else 'Long'} | {age}d | youtu.be/{r['id']} |")

    head = "| Video | Creator | Subs | Views | Channel avg | Avg se kitna zyada | Type | Kitne din purani | Link |\n|---|---|---|---|---|---|---|---|---|"
    md = [f"# Report {datetime.now(IST).strftime('%d %b %Y')} (last {a.days} din)", "", "## Chhote creators (200K se kam subs)", head, *[line(r) for r in small], "",
          "## Bade creators", head, *[line(r) for r in big], "",
          f"Pool: {len(vids)} videos, {len({v['cid'] for v in vids})} creators dekhe (last {a.days} din). Source: YouTube Data API."]
    out = ROOT / (datetime.now(IST).strftime("%Y-%m-%d") + ".md")
    out.write_text("\n".join(md) + "\n")
    print(out)
    print("IDS:", " ".join(r["id"] for r in sel))
    if a.mark:
        for r in sel:
            feat[r["cid"]] = datetime.now(IST).strftime("%Y-%m-%d")
        FEAT.write_text(json.dumps(feat))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("collect"); c.add_argument("--set", type=int, default=0); c.add_argument("--queries", nargs="*")
    c.add_argument("--days", type=int, default=15); c.add_argument("--channels", type=int, default=80)
    r = sp.add_parser("report"); r.add_argument("--days", type=int, default=15); r.add_argument("--mark", action="store_true")
    a = ap.parse_args()
    collect(a) if a.cmd == "collect" else report(a)
