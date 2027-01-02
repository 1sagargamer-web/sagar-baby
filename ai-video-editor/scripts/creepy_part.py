"""Cut one vertical Short 'Part N' out of a long 16:9 horror video (Creepy Crow).
python3 scripts/creepy_part.py SRC.mp4 OUT.mp4 --start S --end E --part N --sub "hook text" [--title "99 की गिनती"]
Layout 1080x1920: blurred bg, centre crop 1536x864 (x192,y150) scaled to 1080x608 at y=656 (slight zoom, sides kept),
red horror title + subtitle + PART badge on top, 'आगे क्या हुआ' bottom; last 10 s end card: PART N+1 चाहिए? कमेंट. No credit text on video (credit only in description)."""
import argparse, subprocess, tempfile, os
from playwright.sync_api import sync_playwright
FONT = os.environ.get("CC_FONT", "/home/user/work/cc/FreeSansBold.ttf")
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--start", type=float, required=True); ap.add_argument("--end", type=float, required=True)
ap.add_argument("--part", type=int, required=True); ap.add_argument("--sub", required=True)
ap.add_argument("--title", default="99 की गिनती")
ap.add_argument("--final", action="store_true", help="last part: end card asks for SEASON 2")
a = ap.parse_args()
dur = a.end - a.start
top = f'''<div class="t o" style="top:150px;font-size:185px;color:#e10914;text-shadow:0 0 40px #f00,0 0 90px #7a0000">{a.title}</div>
<div class="t o" style="top:395px;font-size:92px;color:#fff">{a.sub}</div>
<div style="position:absolute;left:340px;top:520px;width:400px;height:96px;background:#e10914;border:6px solid #000;border-radius:18px;text-align:center;font-size:72px;font-weight:900;color:#fff;line-height:96px;box-shadow:0 0 30px #f00">PART {a.part}</div>'''
normal = '''<div class="t o" style="top:1330px;font-size:84px;color:#ffe14d">आगे क्या हुआ? 😨</div>
<div class="t o" style="top:1450px;font-size:68px;color:#fff">अगला पार्ट: SUBSCRIBE करो 🔔</div>'''
n = "SEASON 2" if a.final else a.part + 1
if a.final:
    end = '''<div class="t o" style="top:1290px;font-size:92px;color:#ffe14d">SEASON 2 चाहिए? 😱</div>
<div class="t o" style="top:1420px;font-size:80px;color:#fff">कमेंट में लिखो <span style="color:#e10914">"SEASON 2"</span> 👇</div>
<div class="t o" style="top:1540px;font-size:62px;color:#fff">और SUBSCRIBE करो 🔔</div>'''
else:
    end = f'''<div class="t o" style="top:1290px;font-size:92px;color:#ffe14d">PART {n} चाहिए? 😱</div>
    <div class="t o" style="top:1420px;font-size:80px;color:#fff">कमेंट में लिखो <span style="color:#e10914">"PART {n}"</span> 👇</div>
    <div class="t o" style="top:1540px;font-size:62px;color:#fff">और SUBSCRIBE करो 🔔</div>'''
def page(body):
    return f'''<html><body style="margin:0;width:1080px;height:1920px;background:transparent;font-family:FS,'Noto Color Emoji';position:relative;overflow:hidden">
<style>@font-face{{font-family:FS;src:url(file://{FONT})}}.t{{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;line-height:1.05}}.o{{-webkit-text-stroke:16px #000;paint-order:stroke fill}}</style>{body}</body></html>'''
d = tempfile.mkdtemp()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
    for name, body in (("n", top + normal), ("e", top + end)):
        open(f"{d}/{name}.html", "w").write(page(body))
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.goto(f"file://{d}/{name}.html"); pg.wait_for_timeout(800)
        pg.screenshot(path=f"{d}/{name}.png", omit_background=True)
    b.close()
cut = dur - 10
fc = (f"[0:v]fps=30,split=2[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:5,eq=brightness=-0.35[bg];"
      f"[b]crop=1536:864:192:150,scale=1080:608[fg];[bg][fg]overlay=0:656[m];[m][1:v]overlay=0:0:enable='lt(t,{cut})'[m2];"
      f"[m2][2:v]overlay=0:0:enable='gte(t,{cut})',format=yuv420p[v];[0:a]afade=t=in:d=0.2,afade=t=out:st={dur-1.2}:d=1.2[a]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a.start), "-t", str(dur), "-i", a.src, "-i", f"{d}/n.png", "-i", f"{d}/e.png",
                "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", a.out], check=True)
print("done", a.out, round(dur, 1))
