"""Experiment tracker for the Uth Ja Sagar channel: which CATEGORY / FORMAT gets views?

Usage:
    python3 scripts/yt_experiments.py --channel uth-ja-sagar            # refresh views and print a table + category summary
    python3 scripts/yt_experiments.py --channel uth-ja-sagar --add EP DATE SLOT CATEGORY "TITLE" YOUTUBE_ID

channels/uth-ja-sagar/experiments.csv columns: ep,date,slot,category,title,youtube_id,views_now,likes_now,age_days,views_per_day
Categories used: moral-animal | emotional-human | facts-mystery | krishna-kahani | relatable-family | light-horror | motivation-quote
Judge a category only after >= 3 videos and >= 72 h each (views are tiny and noisy). Never conclude from one video.
"""
import csv
import json
import statistics as st
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from yt_common import access_token

CSV = Path(__file__).resolve().parent.parent / "channels" / "uth-ja-sagar" / "experiments.csv"
COLS = ["ep", "date", "slot", "category", "title", "youtube_id", "views_now", "likes_now", "age_days", "views_per_day"]


def main() -> None:
    args = [a for a in sys.argv[1:]]
    rows = list(csv.DictReader(open(CSV))) if CSV.exists() else []
    if "--add" in args:
        i = args.index("--add")
        ep, date, slot, cat, title, vid = args[i + 1:i + 7]
        rows.append({"ep": ep, "date": date, "slot": slot, "category": cat, "title": title, "youtube_id": vid})
    tok = access_token()
    ids = [r["youtube_id"] for r in rows]
    stats = {}
    for k in range(0, len(ids), 50):
        out = subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/videos?part=statistics,snippet&id=" + ",".join(ids[k:k + 50]),
                              "-H", "Authorization: Bearer " + tok], capture_output=True, text=True).stdout
        for v in json.loads(out).get("items", []):
            stats[v["id"]] = (int(v["statistics"].get("viewCount", 0)), int(v["statistics"].get("likeCount", 0)), v["snippet"]["publishedAt"])
    now = datetime.now(timezone.utc)
    for r in rows:
        v = stats.get(r["youtube_id"])
        if v:
            age = max(0.5, (now - datetime.fromisoformat(v[2].replace("Z", "+00:00"))).total_seconds() / 86400)
            r.update(views_now=v[0], likes_now=v[1], age_days=round(age, 1), views_per_day=round(v[0] / age, 1))
    with open(CSV, "w", newline="") as f:
        w = csv.DictWriter(f, COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{'ep':>5} {'cat':<17} {'views':>5} {'v/day':>6}  title")
    for r in rows:
        print(f"{r['ep']:>5} {r['category']:<17} {r.get('views_now', ''):>5} {r.get('views_per_day', ''):>6}  {r['title'][:50]}")
    print("\nBy category (only videos older than 3 days):")
    cats = {}
    for r in rows:
        if r.get("age_days") and float(r["age_days"]) >= 3:
            cats.setdefault(r["category"], []).append(float(r["views_per_day"]))
    for c, v in sorted(cats.items(), key=lambda x: -st.median(x[1])):
        print(f"{c:<17} n={len(v):>2}  median {st.median(v):6.1f} views/day  best {max(v):6.1f}")


if __name__ == "__main__":
    main()
