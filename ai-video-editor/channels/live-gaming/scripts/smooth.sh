#!/usr/bin/env bash
# Smooths a choppy screen/webcam recording (OBS dropped frames): removes the repeated frames, then
# motion-interpolates back to a steady 30 fps. Works in 10 s chunks (1 s overlap) run in parallel.
# usage: smooth.sh <in.mkv> <start_s> <dur_s> <out.mp4> [pre-filter, e.g. "crop=1440:1080:240:0,scale=960:720"]
set -euo pipefail
IN=$1; SS=$2; DUR=$3; OUT=$4; PRE=${5:-null}
W=$(mktemp -d); N=$(python3 -c "import math;print(math.ceil($DUR/10))")
chunk() { i=$1; s=$(python3 -c "print($SS+$i*10)"); d=$(python3 -c "print(min(10,$DUR-$i*10))"); ps=$(python3 -c "print(max(0,$s-1))"); lead=$(python3 -c "print($s-$ps)")
  ffmpeg -y -v error -ss $ps -t $(python3 -c "print($d+$lead+1)") -i "$IN" -an \
   -vf "$PRE,mpdecimate=hi=64*3:lo=64*2:frac=0.1,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,fps=30,trim=start=$lead:duration=$d,setpts=PTS-STARTPTS" \
   -c:v libx264 -preset veryfast -crf 14 -g 30 -r 30 -pix_fmt yuv420p "$W/c$(printf %03d $i).mp4"; }
export -f chunk; export IN SS DUR PRE W
seq 0 $((N-1)) | xargs -P 4 -I{} bash -c 'chunk {}'
for f in $W/c*.mp4; do echo "file '$f'"; done > $W/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $W/list.txt -c copy "$OUT"
echo SMOOTH_DONE $OUT
