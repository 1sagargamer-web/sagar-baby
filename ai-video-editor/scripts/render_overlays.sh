#!/bin/bash
# Render every overlay spec in <dir>/<name>/intro.json to <dir>/<name>.webm (transparent), skipping unchanged ones.
# Usage: scripts/render_overlays.sh projects/ep01/ov   (run from the channel folder)
set -u
HF="node /home/user/sagar-baby/ai-video-editor/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
for spec in "$1"/o*/intro.json; do
  d=$(dirname "$spec"); n=$(basename "$d"); out="$1/$n.webm"
  sum=$(md5sum "$spec" | cut -d' ' -f1)
  if [ -s "$out" ] && [ -f "$d/.done" ] && [ "$(cat "$d/.done")" = "$sum" ]; then continue; fi
  ln -sfn ../../assets "$d/assets"
  cp -n "$(dirname "$0")/../channels/main-channel/projects/ep01/intro/hyperframes.json" "$d/" 2>/dev/null
  [ -f "$d/package.json" ] || printf '{"name":"%s","private":true,"type":"module"}\n' "$n" > "$d/package.json"
  (cd "$d" && python3 /home/user/sagar-baby/ai-video-editor/scripts/make_reaction_intro.py intro.json >/dev/null \
     && $HF render --format webm --fps 30 -o "../$n.webm" >/dev/null 2>&1) && echo "$sum" > "$d/.done" && echo "rendered $n" \
     || echo "FAILED $n"
done
echo ALL_DONE
