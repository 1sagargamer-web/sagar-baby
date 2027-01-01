"""Channel stats for experiments: python3 scripts/yt_stats.py [--n 60]
Prints per video: id, views, likes, comments, category, title length, description length, tags, publish time, title.
Experiment log lives in daily/experiments.md (what was varied per video)."""
import json, subprocess, sys
from yt_common import access_token
t = access_token()
def get(u): return json.loads(subprocess.run(["curl", "-sS", u, "-H", f"Authorization: Bearer {t}"], capture_output=True, text=True).stdout)
ch = get("https://www.googleapis.com/youtube/v3/channels?part=contentDetails&mine=true")
up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 60
ids, tok = [], ""
while len(ids) < n:
    pl = get(f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=50&playlistId={up}" + (f"&pageToken={tok}" if tok else ""))
    ids += [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
    tok = pl.get("nextPageToken", "")
    if not tok: break
rows = []
for k in range(0, len(ids), 50):
    v = get("https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,status&id=" + ",".join(ids[k:k + 50]))
    rows += v["items"]
print("id | views | likes | cmts | cat | tlen | dlen | tags | publish | title")
for i in rows:
    s, st = i["snippet"], i.get("statistics", {})
    print(i["id"], st.get("viewCount", 0), st.get("likeCount", 0), st.get("commentCount", 0), s.get("categoryId"), len(s["title"].split("#")[0].strip()),
          len(s.get("description", "")), len(s.get("tags", [])), i["status"].get("publishAt") or s["publishedAt"][:16], s["title"][:45], sep=" | ")
