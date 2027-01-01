"""Proof cards for the daily research report: one image per video with the REAL thumbnail, title, channel,
subscribers, views, likes, upload date, length and the exact YouTube link, all read live from the YouTube Data API.
(A real browser screenshot of youtube.com is not possible from the cloud container: YouTube shows a captcha.)

Usage: python3 scripts/yt_proof.py OUTDIR VIDEOID [VIDEOID ...] [--label "Why it is in the report"]
Writes OUTDIR/NN_<id>.png for every video and OUTDIR/sheet.png (all cards in one grid). Images are NOT committed to git.
"""
import base64, html, json, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from yt_common import access_token

IST = timezone(timedelta(hours=5, minutes=30))


def n(x):
    x = int(x)
    return f"{x/1e7:.2f} Cr" if x >= 1e7 else f"{x/1e5:.1f} lakh" if x >= 1e5 else f"{x:,}"


def main():
    args = sys.argv[1:]
    out = Path(args[0]); out.mkdir(parents=True, exist_ok=True)
    ids = [a for a in args[1:]]
    tok = access_token()

    def api(p):
        return json.loads(subprocess.run(["curl", "-sS", "https://www.googleapis.com/youtube/v3/" + p, "-H", "Authorization: Bearer " + tok],
                                         capture_output=True, text=True).stdout)

    vids = {v["id"]: v for v in api("videos?part=snippet,statistics,contentDetails&id=" + ",".join(ids)).get("items", [])}
    chans = {c["id"]: c for c in api("channels?part=statistics&id=" + ",".join({v["snippet"]["channelId"] for v in vids.values()})).get("items", [])}
    now = datetime.now(IST).strftime("%d %b %Y, %I:%M %p IST")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        import os
        exe = next((x for x in ("/usr/bin/google-chrome", "/opt/pw-browsers/chromium") if os.path.isfile(x)), None)
        b = pw.chromium.launch(executable_path=exe, args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 760, "height": 520}, device_scale_factor=1.5)
        files = []
        for k, vid in enumerate(ids, 1):
            v = vids.get(vid)
            if not v:
                print("not found:", vid); continue
            s, st = v["snippet"], v["statistics"]
            ch = chans.get(s["channelId"], {}).get("statistics", {})
            subs = "hidden" if ch.get("hiddenSubscriberCount") else n(ch.get("subscriberCount", 0))
            m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"]["duration"]); h, mi, se = (int(x or 0) for x in m.groups())
            secs = h * 3600 + mi * 60 + se
            kind = "SHORT" if secs <= 180 else "LONG"
            thumb = subprocess.run(["curl", "-sS", "-m", "30", f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"], capture_output=True).stdout
            img = "data:image/jpeg;base64," + base64.b64encode(thumb).decode()
            pub = datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00")).astimezone(IST).strftime("%d %b %Y")
            page = f"""<html><body style="margin:0;background:#0f0f0f;color:#fff;font-family:'FreeSans','Noto Color Emoji',sans-serif;width:760px;height:520px">
<div style="padding:16px"><div style="position:relative;width:728px;height:320px;overflow:hidden;border-radius:12px;background:#000">
<img src="{img}" style="width:100%;height:100%;object-fit:cover"><span style="position:absolute;left:10px;top:10px;background:#cc0000;padding:3px 9px;border-radius:5px;font-weight:700;font-size:15px">{kind} {secs//60}:{secs%60:02d}</span>
<span style="position:absolute;right:10px;bottom:10px;background:rgba(0,0,0,.8);padding:4px 10px;border-radius:6px;font-size:20px;font-weight:700">{n(st.get('viewCount', 0))} views</span></div>
<div style="font-size:21px;font-weight:700;margin-top:10px;line-height:1.25;max-height:54px;overflow:hidden">{html.escape(s['title'])}</div>
<div style="font-size:17px;color:#aaa;margin-top:6px">{html.escape(s['channelTitle'])} &middot; {subs} subscribers &middot; {n(st.get('likeCount', 0))} likes &middot; uploaded {pub}</div>
<div style="font-size:18px;color:#3ea6ff;margin-top:8px;font-weight:700">youtube.com/watch?v={vid}</div>
<div style="font-size:13px;color:#777;margin-top:6px">Data read live from YouTube Data API on {now} (card made by Claude, not a browser screenshot)</div></div></body></html>"""
            pg.set_content(page); pg.wait_for_timeout(300)
            f = out / f"{k:02d}_{vid}.png"; pg.screenshot(path=str(f)); files.append(f); print(f)
        b.close()
    if files:
        from PIL import Image
        ims = [Image.open(f).convert("RGB") for f in files]; w, h = ims[0].size
        cols = 2; rows = (len(ims) + 1) // 2
        sheet = Image.new("RGB", (w * cols, h * rows), (15, 15, 15))
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % cols) * w, (i // cols) * h))
        sheet = sheet.resize((sheet.width // 2, sheet.height // 2)); sheet.save(out / "sheet.png"); print(out / "sheet.png")


if __name__ == "__main__":
    main()
