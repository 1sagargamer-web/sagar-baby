#!/bin/bash
cd /home/user/sagar-baby/ai-video-editor/channels/main-channel
for n in s3-backup-plan s4-mens-on-trip s5-ladki-dekh-rahi s6-katha s7-seedha-kaun-sota s8-motivation s9-serious-topic s10-padhai; do
  python3 ../../scripts/make_short2.py projects/ep01/shorts/$n/short.json 2>&1 | grep -E "saved|Error|Traceback" || echo "FAILED $n"
done
echo ALL8_DONE
