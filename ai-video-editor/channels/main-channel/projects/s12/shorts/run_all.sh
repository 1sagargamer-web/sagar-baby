#!/bin/bash
# renders every shorts/r*/short.json that is not exported yet
cd "$(dirname "$0")/../../../../.."   # -> ai-video-editor
for j in channels/main-channel/projects/s12/shorts/r*/short.json; do
  n=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['name'])" "$j")
  [ -f "channels/main-channel/Export/$n.mp4" ] && { echo "skip $n"; continue; }
  echo "=== $n"; HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 python3 scripts/make_short3.py "$j" 2>&1 | grep -E "saved|levelled|Error|error|Traceback" 
done
echo ALLDONE
