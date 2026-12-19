"""SHORT morning report for Sagar (8:00 IST). Last 20 days only. Prints plain text + writes a card PNG.
Reads research/channels-*.json (from yt_channel_scan.py) and our own channel. Usage:
  python3 yt_morning_report.py --channel uth-ja-sagar [--days 20] [--out <dir>]
"""
import argparse, glob, json, os, statistics as st
from yt_common import CHANNEL
from datetime import datetime, timedelta, timezone

ROOT = os.path.join(os.path.dirname(__file__), "..", "channels")
ap = argparse.ArgumentParser()
ap.add_argument("--days", type=int, default=20)
ap.add_argument("--out", default=".")
a = ap.parse_args()
a.channel = CHANNEL
rd = os.path.join(ROOT, a.channel, "research")
cut = (datetime.now(timezone.utc) - timedelta(days=a.days)).strftime("%Y-%m-%d")
chs = {}
for f in sorted(glob.glob(os.path.join(rd, "channels-*.json"))):
    if f[-15:-5] < cut:
        continue
    for c in json.load(open(f)):
        chs[c["channelId"]] = c
rows = [c for c in chs.values() if c["videos_in_window"] and c["best"]]
rows.sort(key=lambda c: c["avg_views"], reverse=True)
lines = [f"REPORT (last {a.days} days) - {len(chs)} creators checked", "",
         "Creator | Subs | Videos | Avg views | Best video"]
for c in rows[:8]:
    b = c["best"]
    lines.append(f"{c['name'][:22]} | {c['subs']:,} | {c['videos_in_window']} | {c['avg_views']:,} | {b['views']:,} youtube.com/shorts/{b['id']}")
print("\n".join(lines))
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
img = Image.new("RGB", (1080, 140 + 70 * max(1, len(rows[:8]))), (12, 12, 16))
d = ImageDraw.Draw(img)
d.text((30, 25), f"Creators checked: last {a.days} days ({len(chs)} channels)", font=ImageFont.truetype(B, 34), fill=(255, 255, 255))
y = 100
for h, x in (("Creator", 30), ("Subs", 420), ("Vids", 560), ("Avg views", 660), ("Best", 860)):
    d.text((x, y), h, font=ImageFont.truetype(B, 22), fill=(255, 205, 110))
for c in rows[:8]:
    y += 62
    ft = ImageFont.truetype(F, 24)
    d.text((30, y), c["name"][:22], font=ft, fill=(255, 255, 255))
    d.text((420, y), f"{c['subs']:,}", font=ft, fill=(200, 200, 210))
    d.text((560, y), str(c["videos_in_window"]), font=ft, fill=(200, 200, 210))
    d.text((660, y), f"{c['avg_views']:,}", font=ft, fill=(110, 230, 140))
    d.text((860, y), f"{c['best']['views']:,}", font=ft, fill=(200, 200, 210))
    d.text((30, y + 28), "youtube.com/shorts/" + c["best"]["id"], font=ImageFont.truetype(F, 15), fill=(110, 170, 255))
os.makedirs(a.out, exist_ok=True)
img.save(os.path.join(a.out, "morning-report.png"))
