"""Cancel the schedule of an uploaded video: it stays PRIVATE with no publish time.

Usage: python3 scripts/yt_unschedule.py --channel uth-ja-sagar <videoId> [<videoId> ...]
Costs 50 quota units per video.
"""
import json
import subprocess
import sys

from yt_common import access_token

ids = [x for x in sys.argv[1:] if not x.startswith("--") and x != "uth-ja-sagar"]
if not ids:
    sys.exit(__doc__)
for vid in ids:
    body = {"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "publishAt": None}}
    r = json.loads(subprocess.run(["curl", "-sS", "-X", "PUT", "https://www.googleapis.com/youtube/v3/videos?part=status",
                                   "-H", "Authorization: Bearer " + access_token(), "-H", "Content-Type: application/json",
                                   "-d", json.dumps(body)], capture_output=True, text=True).stdout)
    st = r.get("status", {})
    print(vid, st.get("privacyStatus"), "publishAt:", st.get("publishAt"), "" if "status" in r else json.dumps(r)[:200])
