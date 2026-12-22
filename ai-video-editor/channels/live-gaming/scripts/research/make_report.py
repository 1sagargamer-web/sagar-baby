#!/usr/bin/env python3
"""Sagar ki report ko graph + clickable-link page (HTML) me banata hai.
Use: python3 make_report.py data.json out.html
data.json: {"date":"22 Dec","type":"...","why":["line1","line2","line3"],
 "videos":[{"id","channel","subs","title","views","avg","times","days","vviews","vavg"(numbers)}]}
Thumbnails https://i.ytimg.com/vi/<id>/hqdefault.jpg ko page me embed karta hai (remote image artifact me nahi chalti)."""
import sys,json,io,base64,html,urllib.request
from PIL import Image
d=json.load(open(sys.argv[1]));V=d["videos"]
def th(i):
    im=Image.open(io.BytesIO(urllib.request.urlopen("https://i.ytimg.com/vi/%s/hqdefault.jpg"%i).read())).convert("RGB").resize((240,180))
    b=io.BytesIO();im.save(b,"JPEG",quality=70);return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
mx=max(v["vtimes"] for v in V)
rows="";bars=""
import math
for n,v in enumerate(V,1):
    u="https://youtu.be/"+v["id"];e=html.escape
    w=max(4,100*math.log10(v["vtimes"]+1)/math.log10(mx+1))
    bars+=f'<a class="bar" href="{u}" target="_blank"><span class="bl">{n}. {e(v["channel"])}</span><span class="bt"><i style="width:{w:.0f}%"></i></span><b>{e(v["times"])}</b></a>'
    rows+=f'<tr><td>{n}</td><td><a href="{u}" target="_blank"><img src="{th(v["id"])}"></a></td><td><a href="{u}" target="_blank">{e(v["title"])}</a></td><td>{e(v["channel"])}</td><td>{e(v["subs"])}</td><td>{e(v["views"])}</td><td>{e(v["avg"])}</td><td class="g">{e(v["times"])}</td><td>{e(v["days"])}</td><td><a class="btn" href="{u}" target="_blank">Video dekho ▶</a></td></tr>'
why="".join(f"<li>{html.escape(x)}</li>" for x in d["why"])
open(sys.argv[2],"w").write(f'''<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SagarisLive report {html.escape(d["date"])}</title>
<meta name="claude:search" content="Daily YouTube research report for a gaming channel: bar chart of which videos got many times their channel average views, plus a table with thumbnail, views, subscribers, average and a clickable link for each video.">
<style>body{{font-family:system-ui,sans-serif;background:#111;color:#eee;margin:0;padding:16px}}h1{{font-size:20px;color:#ffd54a}}.box{{background:#1c1c1c;border-radius:10px;padding:12px 16px;margin:12px 0}}
.bar{{display:flex;align-items:center;gap:8px;text-decoration:none;color:#eee;margin:6px 0}}.bl{{width:170px;font-size:13px}}.bt{{flex:1;background:#2a2a2a;border-radius:4px;height:18px}}.bt i{{display:block;height:18px;background:#4caf50;border-radius:4px}}.bar b{{width:60px;color:#7CFC9A}}
table{{border-collapse:collapse;width:100%;font-size:13px}}th,td{{padding:6px;border-bottom:1px solid #333;text-align:left;vertical-align:middle}}th{{color:#aaa}}img{{width:150px;border-radius:6px;display:block}}a{{color:#8ab4ff}}.g{{color:#7CFC9A;font-weight:700}}.btn{{background:#c62828;color:#fff;padding:6px 10px;border-radius:6px;text-decoration:none;white-space:nowrap}}small{{color:#999}}.w{{overflow-x:auto}}</style></head><body>
<h1>{html.escape(d["date"])} report: {html.escape(d["type"])}</h1>
<div class="box"><b>Graph: average se kitne guna zyada views</b> <small>(bar log scale me; bar par click = video khulega)</small>{bars}</div>
<div class="box w"><table><tr><th>#</th><th>Thumbnail</th><th>Title</th><th>Channel</th><th>Subs</th><th>Views</th><th>Channel avg</th><th>Guna</th><th>Din</th><th>Link</th></tr>{rows}</table></div>
<div class="box"><b>Kya banao aur kyun</b><ul>{why}</ul><small>{html.escape(d.get("note",""))}</small></div></body></html>''')
