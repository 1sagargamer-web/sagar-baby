#!/bin/bash
cd /home/user/sagar-baby/ai-video-editor
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
for n in 02 03 04 05 06 07; do python3 scripts/make_short3.py channels/main-channel/projects/s13/shorts/s$n/short.json > /tmp/s13-$n.log 2>&1; echo "s$n done" >> /tmp/s13-all.log; done
