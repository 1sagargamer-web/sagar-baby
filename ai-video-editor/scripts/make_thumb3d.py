"""Baby-Bobo-style thumbnail from a 3D long-video project (style only: big faces, cut-out characters with white outline, blurred bright background).
Usage: python3 scripts/make_thumb3d.py projects/<n> out_prefix   (renders shots listed in SHOTS)"""
import glob, os, re, shutil, subprocess, sys
from PIL import Image, ImageEnhance, ImageFilter, ImageChops
import numpy as np

CLI = os.path.abspath(".agents/skills/hyperframes/scripts/plugin-cli.mjs")
# name: (time, cam pos, look at, fov)
SHOTS = {
 "A": (96, (3.5, 2.1, 5.0), (3.4, 1.95, 0), 40),
 "B": (124, (3.2, 2.1, 5.0), (3.2, 1.95, 0), 40),
 "C": (225, (-3.2, 2.2, 5.2), (-3.3, 1.9, 0), 42),
 "D": (330, (3.2, 2.1, 5.0), (3.2, 1.95, 0), 40),
 "F": (225, (-3.9, 2.0, 6.6), (-3.9, 1.5, 0), 44),
 "G": (225, (-2.6, 2.0, 6.0), (-2.9, 1.5, 0), 44),
 "H": (200, (-3.9, 2.0, 6.6), (-3.9, 1.5, 0), 44),
 "I": (200, (-2.8, 2.1, 6.4), (-2.4, 1.5, 0), 46),
 "E": (20, (-1.0, 2.3, 4.6), (-1.0, 2.1, 0), 36),
}

def run(proj, tmp, mode, shot):
    t, pos, look, fov = SHOTS[shot]
    html = open(os.path.join(proj, "index.html")).read()
    inj = ("cam.fov=%s;cam.updateProjectionMatrix();cam.position.set(%s);cam.lookAt(%s);" % (fov, ",".join(map(str, pos)), ",".join(map(str, look))))
    if mode == "char":
        inj = ("S.background=new THREE.Color(0xff00ff);S.fog.near=1e5;S.fog.far=2e5;for(const k in scenes)scenes[k].visible=false;ground.visible=false;clouds.forEach(c=>c.visible=false);" + inj)
    html = html.replace("R.render(S,cam);", inj + "R.setSize(1920,1080,false);R.render(S,cam);", 1)
    html = html.replace("</style>", ".cap,#title,#watermark{display:none!important}</style>", 1)
    html = re.sub(r"<audio[^>]*></audio>", "", html)
    if os.environ.get("CHARS_V2"):
        eye_js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars_v2_eye.js")).read()
        html = re.sub(r"function eye\(.*?return e;\}\n", lambda m: eye_js, html, count=1, flags=re.S)
        html = html.replace("(c,r=.55)=>", "(c,r=.38)=>", 1)
        html = html.replace("S.add(hemi);", "S.add(hemi);{const rl=new THREE.DirectionalLight(0xfff0d8,1.0);rl.position.set(-6,5,-7);S.add(rl);}", 1)
    d = os.path.join(tmp, mode + shot)
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d)
    for f in os.listdir(proj):
        if f in ("assets", "index.html", ".hyperframes", "cb.log", "render.log"): continue
        s = os.path.join(proj, f)
        if os.path.isfile(s): shutil.copy(s, d)
    os.makedirs(os.path.join(d, "assets"))
    open(os.path.join(d, "index.html"), "w").write(html)
    env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1", DO_NOT_TRACK="1")
    r = subprocess.run(["node", CLI, "snapshot", "--at", str(t)], cwd=d, env=env, capture_output=True, text=True); print(r.stdout[-300:], r.stderr[-300:]) if r.returncode else None
    return glob.glob(d + "/.hyperframes/artifacts/snapshots/*/frame-00-at-*.png")[0]

def compose(bgp, chp, out):
    bg = Image.open(bgp).convert("RGB").resize((1920, 1080))
    ch = np.array(Image.open(chp).convert("RGB").resize((1920, 1080))).astype(int)
    dist = np.abs(ch[:, :, 0] - 255) + ch[:, :, 1] * 1.0 + np.abs(ch[:, :, 2] - 255)
    a = np.clip((dist - 40) / 60, 0, 1)
    alpha = Image.fromarray((a * 255).astype("uint8")).filter(ImageFilter.MinFilter(3))
    chim = Image.fromarray(ch.astype("uint8")).convert("RGB")
    bgb = bg.filter(ImageFilter.GaussianBlur(14))
    bgb = ImageEnhance.Color(bgb).enhance(1.35); bgb = ImageEnhance.Brightness(bgb).enhance(1.12)
    # white outline + soft glow
    grow = alpha.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(2))
    glow = alpha.filter(ImageFilter.MaxFilter(61)).filter(ImageFilter.GaussianBlur(22))
    base = Image.composite(Image.new("RGB", bg.size, (255, 255, 235)), bgb, glow.point(lambda v: int(v * .45)))
    base = Image.composite(Image.new("RGB", bg.size, (255, 255, 255)), base, grow)
    chim = ImageEnhance.Color(chim).enhance(1.3); chim = ImageEnhance.Contrast(chim).enhance(1.08); chim = ImageEnhance.Brightness(chim).enhance(1.12)
    chim = chim.filter(ImageFilter.UnsharpMask(2, 70, 2))
    final = Image.composite(chim, base, alpha)
    final.resize((1280, 720), Image.LANCZOS).save(out, quality=93)

if __name__ == "__main__":
    proj, prefix = sys.argv[1], sys.argv[2]
    tmp = os.path.join(os.path.dirname(prefix) or ".", "th3d_tmp"); os.makedirs(tmp, exist_ok=True)
    only = sys.argv[3:] or list(SHOTS)
    for s in only:
        bgp = run(proj, tmp, "bg", s); chp = run(proj, tmp, "char", s)
        compose(bgp, chp, "%s_%s.jpg" % (prefix, s)); print("done", s)
