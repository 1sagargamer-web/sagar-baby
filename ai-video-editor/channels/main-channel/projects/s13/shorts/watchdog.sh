#!/bin/bash
# keeps building s02..s07 until every mp4 exists; restarts a short if its process died
cd /home/user/sagar-baby/ai-video-editor
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
E=channels/main-channel/Export
while true; do
  todo=""
  for n in 02 03 04 05 06 07; do
    ls $E/s13-s$n-*-v1.mp4 >/dev/null 2>&1 || { todo=$n; break; }
  done
  [ -z "$todo" ] && { echo ALLDONE >> /tmp/s13-all.log; break; }
  if ! pgrep -f "make_short3.py" >/dev/null; then
    echo "start s$todo" >> /tmp/s13-all.log
    python3 scripts/make_short3.py channels/main-channel/projects/s13/shorts/s$todo/short.json > /tmp/s13-$todo.log 2>&1
  fi
  sleep 10
done
