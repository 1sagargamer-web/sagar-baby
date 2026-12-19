"""Report card images with the REAL numbers from the YouTube API, one row per video: thumbnail, EP, title, status, views, likes, comments, link.
Sagar's rule (19 Dec 2026): every report must come with proof he can check on YouTube, so every report includes these cards + the links.
(Real YouTube page screenshots are impossible from the cloud: Google blocks the datacenter IP with a bot check. This card is drawn from the API data.)

Usage: python3 scripts/yt_report_card.py --channel uth-ja-sagar [--last 8] [--out DIR]
Writes DIR/report-1.png, report-2.png ... (4 videos per image) and prints the links. Send the PNGs with SendUserFile.
"""
import csv
import io
import json
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from yt_common import access_token

CSV = Path(__file__).resolve().parent.parent / "channels" / "uth-ja-sagar" / "experiments.csv"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
IST = timezone(timedelta(hours=5, minutes=30))


def arg(name, default):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else default


def fnt(p, s):
    return ImageFont.truetype(p, s)


def main():
    last = int(arg("--last", 8))
    out = Path(arg("--out", "/tmp/report-cards"))
    out.mkdir(parents=True, exist_ok=True)
    rows = [r for r in csv.DictReader(open(CSV)) if r["youtube_id"] and "replaced" not in r["category"]][-last:]
    tok = access_token()
    ids = [r["youtube_id"] for r in rows]
    res = subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/videos?part=statistics,snippet,status&id=" + ",".join(ids),
                          "-H", "Authorization: Bearer " + tok], capture_output=True, text=True).stdout
    info = {v["id"]: v for v in json.loads(res).get("items", [])}
    now = datetime.now(IST).strftime("%d %b %Y, %H:%M IST")
    pages = [rows[i:i + 4] for i in range(0, len(rows), 4)]
    for pi, page in enumerate(pages, 1):
        img = Image.new("RGB", (1080, 130 + 330 * len(page) + 70), (14, 14, 18))
        d = ImageDraw.Draw(img)
        d.text((40, 28), "Uth Ja Sagar: video report", font=fnt(BOLD, 44), fill=(255, 255, 255))
        d.text((40, 88), f"Real numbers from the YouTube API, taken {now}", font=fnt(REG, 26), fill=(170, 170, 180))
        y = 130
        for r in page:
            v = info.get(r["youtube_id"])
            d.rounded_rectangle((30, y, 1050, y + 310), 18, fill=(28, 28, 36))
            thumb = None
            if v:
                try:
                    url = v["snippet"]["thumbnails"].get("medium", {}).get("url").replace("i9.ytimg.com", "i.ytimg.com")
                    thumb = Image.open(io.BytesIO(urllib.request.urlopen(url, timeout=15).read())).convert("RGB").resize((320, 180))
                except Exception:
                    thumb = None
            if thumb is None:
                thumb = Image.new("RGB", (320, 180), (45, 45, 55))
                ImageDraw.Draw(thumb).text((20, 70), "thumbnail not public yet", font=fnt(REG, 24), fill=(150, 150, 160))
            img.paste(thumb, (50, y + 20))
            st = v["status"] if v else {}
            s = v["statistics"] if v else {}
            if v and st.get("privacyStatus") == "public":
                status, col = "PUBLIC", (90, 220, 120)
            elif v and st.get("publishAt"):
                t = datetime.fromisoformat(st["publishAt"].replace("Z", "+00:00")).astimezone(IST)
                status, col = "SCHEDULED " + t.strftime("%d %b %H:%M IST"), (255, 200, 80)
            else:
                status, col = "PRIVATE", (200, 120, 120)
            d.text((400, y + 18), f'{r["ep"]}   {status}', font=fnt(BOLD, 30), fill=col)
            title = (v["snippet"]["title"] if v else r["title"]).split(" #")[0]
            title = "".join(ch for ch in title if ord(ch) < 0x2000 or 0x2010 <= ord(ch) < 0x2100).strip()
            d.text((400, y + 62), title[:46] + ("..." if len(title) > 46 else ""), font=fnt(BOLD, 26), fill=(255, 255, 255))
            d.text((400, y + 108), f'{int(s.get("viewCount", 0)):,} views', font=fnt(BOLD, 44), fill=(255, 214, 120))
            d.text((400, y + 170), f'likes {int(s.get("likeCount", 0)):,}    comments {int(s.get("commentCount", 0)):,}', font=fnt(REG, 26), fill=(200, 200, 210))
            d.text((50, y + 218), f'youtube.com/shorts/{r["youtube_id"]}', font=fnt(REG, 26), fill=(120, 180, 255))
            d.text((50, y + 262), "Open this link on YouTube to check the same video and numbers", font=fnt(REG, 20), fill=(130, 130, 140))
            y += 330
        d.text((40, y + 14), "Source: YouTube Data API (not a screenshot: Google blocks cloud screenshots)", font=fnt(REG, 20), fill=(130, 130, 140))
        p = out / f"report-{pi}.png"
        img.save(p)
        print(p)
    for r in rows:
        print(r["ep"], f'https://www.youtube.com/shorts/{r["youtube_id"]}')


if __name__ == "__main__":
    main()
