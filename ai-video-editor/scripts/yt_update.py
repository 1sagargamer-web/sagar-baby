"""Update an existing YouTube video: metadata, kids flag, schedule, thumbnail.
python3 scripts/yt_update.py --id VIDEOID --meta meta.json [--thumb t.jpg] [--publish-at 2026-12-13T13:30:00Z] [--kids] [--synthetic]
With --publish-at the video becomes private + scheduled. NEVER use without the owner's explicit OK for a time."""
import argparse, json, subprocess
from pathlib import Path
from yt_common import access_token

def curl(*a): return subprocess.run(["curl", "-sS", *a], capture_output=True, text=True, check=True).stdout

ap = argparse.ArgumentParser()
ap.add_argument("--id", required=True); ap.add_argument("--meta", required=True)
ap.add_argument("--thumb"); ap.add_argument("--publish-at"); ap.add_argument("--kids", action="store_true"); ap.add_argument("--synthetic", action="store_true"); ap.add_argument("--public", action="store_true")
a = ap.parse_args(); tok = access_token(); m = json.loads(Path(a.meta).read_text())
status = {"privacyStatus": "private" if a.publish_at else ("public" if a.public else "unlisted"), "selfDeclaredMadeForKids": bool(a.kids), "embeddable": True, "publicStatsViewable": True}
if a.publish_at: status["publishAt"] = a.publish_at
if a.synthetic: status["containsSyntheticMedia"] = True
body = {"id": a.id, "snippet": {"title": m["title"][:100], "description": m["description"], "tags": m.get("tags", []),
        "categoryId": m.get("categoryId", "1"), "defaultLanguage": "hi", "defaultAudioLanguage": "hi"}, "status": status}
r = json.loads(curl("-X", "PUT", "https://www.googleapis.com/youtube/v3/videos?part=snippet,status", "-H", f"Authorization: Bearer {tok}",
                    "-H", "Content-Type: application/json", "-d", json.dumps(body)))
print("update:", r.get("status", r.get("error", r)))
if a.thumb:
    t = json.loads(curl("-X", "POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={a.id}", "-H", f"Authorization: Bearer {tok}",
                        "-H", "Content-Type: image/jpeg", "--data-binary", f"@{a.thumb}"))
    print("thumbnail:", "ok" if "items" in t else json.dumps(t.get("error", t))[:300])
