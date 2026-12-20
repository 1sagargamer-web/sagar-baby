"""Scan many creator channels cheaply (about 2-3 quota units per channel, no search).
Takes channel ids from the research JSONs of the last --days days (plus --ids), skips channels already scanned in the last 7 days,
and for each reads subscribers + uploads of the last --days days (views each, average, best).
Output: research/channels-<date>.json and research/scanned.json (memory of what was scanned, so we always look at NEW creators).
Usage: python3 yt_channel_scan.py --channel uth-ja-sagar [--days 20] [--max 60] [--ids UCxxx ...]
"""
import argparse, glob, json, os, statistics as st, subprocess, sys
from datetime import datetime, timedelta, timezone
from yt_common import access_token, CHANNEL

ROOT = os.path.join(os.path.dirname(__file__), "..", "channels")


def api(tok, path):
    out = subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/" + path, "-H", "Authorization: Bearer " + tok],
                         capture_output=True, text=True).stdout
    return json.loads(out)


def secs(iso):
    import re
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0) if m else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=20)
    ap.add_argument("--max", type=int, default=60)
    ap.add_argument("--ids", nargs="*", default=[])
    a = ap.parse_args()
    a.channel = CHANNEL
    rd = os.path.join(ROOT, a.channel, "research")
    mem_p = os.path.join(rd, "scanned.json")
    mem = json.load(open(mem_p)) if os.path.exists(mem_p) else {}
    now = datetime.now(timezone.utc)
    ids = list(a.ids)
    for f in sorted(glob.glob(os.path.join(rd, "20*.json")), reverse=True)[:12]:
        try:
            for v in json.load(open(f)):
                ids.append(v["channelId"])
        except Exception:
            pass
    fresh = []
    for c in dict.fromkeys(ids):
        t = mem.get(c)
        if t and (now - datetime.fromisoformat(t)).days < 7:
            continue
        fresh.append(c)
    fresh = fresh[: a.max]
    print(f"{len(fresh)} new channels to scan")
    tok = access_token()
    since = now - timedelta(days=a.days)
    res = []
    for i in range(0, len(fresh), 50):
        chunk = fresh[i:i + 50]
        d = api(tok, "channels?part=snippet,statistics,contentDetails&id=" + ",".join(chunk))
        for ch in d.get("items", []):
            up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
            pl = api(tok, f"playlistItems?part=contentDetails&maxResults=30&playlistId={up}")
            vids = [x["contentDetails"]["videoId"] for x in pl.get("items", [])
                    if datetime.fromisoformat(x["contentDetails"].get("videoPublishedAt", "1970-01-01T00:00:00Z").replace("Z", "+00:00")) >= since]
            rows = []
            if vids:
                vd = api(tok, "videos?part=snippet,statistics,contentDetails&id=" + ",".join(vids[:50]))
                for v in vd.get("items", []):
                    rows.append({"id": v["id"], "title": v["snippet"]["title"], "views": int(v["statistics"].get("viewCount", 0)),
                                 "secs": secs(v.get("contentDetails", {}).get("duration")), "published": v["snippet"]["publishedAt"][:10]})
            views = [r["views"] for r in rows]
            res.append({"channelId": ch["id"], "name": ch["snippet"]["title"], "subs": int(ch["statistics"].get("subscriberCount", 0)),
                        "videos_in_window": len(rows), "avg_views": int(st.mean(views)) if views else 0,
                        "best": max(rows, key=lambda r: r["views"]) if rows else None})
            mem[ch["id"]] = now.isoformat()
    out = os.path.join(rd, f"channels-{now:%Y-%m-%d}.json")
    old = json.load(open(out)) if os.path.exists(out) else []
    json.dump(old + res, open(out, "w"), indent=1)
    json.dump(mem, open(mem_p, "w"))
    print(f"scanned {len(res)} channels -> {out}")


main()
