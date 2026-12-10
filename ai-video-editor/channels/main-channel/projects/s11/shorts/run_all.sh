#!/bin/bash
# renders every reel config made by gen.py (skips ones already exported)
cd /home/user/sagar-baby/ai-video-editor
for d in channels/main-channel/projects/s11/shorts/top*/; do
  n=$(basename $d)
  if [ -f "channels/main-channel/Export/s11-$n-v1.mp4" ]; then continue; fi
  python3 scripts/make_short3.py ${d}short.json > ${d}run.log 2>&1 && echo "OK $n" || echo "FAIL $n"
done
echo ALLDONE
