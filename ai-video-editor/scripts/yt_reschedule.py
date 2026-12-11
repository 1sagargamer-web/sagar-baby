"""Change the public time of an uploaded (private/scheduled) video.

Usage: python3 scripts/yt_reschedule.py --channel uth-ja-sagar <videoId> <UTC time e.g. 2026-12-12T02:30:00Z> [<videoId> <time> ...]
Costs 50 quota units per video. Never use a time in the past or a slot that is already taken.
"""
import json
import subprocess
import sys

from yt_common import access_token

a = [x for x in sys.argv[1:] if not x.startswith("--") and x != "uth-ja-sagar"]
if len(a) < 2 or len(a) % 2:
    sys.exit(__doc__)
for vid, when in zip(a[0::2], a[1::2]):
    body = {"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "publishAt": when}}
    r = json.loads(subprocess.run(["curl", "-sS", "-X", "PUT", "https://www.googleapis.com/youtube/v3/videos?part=status",
                                   "-H", "Authorization: Bearer " + access_token(), "-H", "Content-Type: application/json",
                                   "-d", json.dumps(body)], capture_output=True, text=True).stdout)
    st = r.get("status", {})
    print(vid, st.get("privacyStatus"), "publishAt:", st.get("publishAt"), "" if "status" in r else json.dumps(r)[:200])
