#!/bin/bash
# usage: mix_talk.sh <raw_video> <sfx.wav> <out_mix.wav> [target_lufs=-14] [sfx_db=-9]
# voice: highpass 80 + compressor, SFX mixed under it (sfx_db), then loudness to target (stereo-measured) + limiter.
set -e
RAW="$1"; SFX="$2"; OUT="$3"; T="${4:--14}"; SDB="${5:--9}"
F="[0:a]highpass=f=80,acompressor=threshold=-21dB:ratio=3:attack=5:release=90:makeup=3,pan=stereo|c0=c0|c1=c0,volume=-8dB[v];[1:a]volume=${SDB}dB[s];[v][s]amix=inputs=2:normalize=0:duration=first[m]"
TMP=$(mktemp -d)
ffmpeg -v error -y -i "$RAW" -i "$SFX" -filter_complex "$F" -map "[m]" -ar 48000 -c:a pcm_f32le "$TMP/pre.wav"
I=$(ffmpeg -hide_banner -nostats -i "$TMP/pre.wav" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
G=$(python3 -c "print(round($T - ($I),2))")
echo "pre loudness $I LUFS -> gain $G dB"
ffmpeg -v error -y -i "$TMP/pre.wav" -af "volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled" -ar 48000 -c:a pcm_s16le "$OUT"
ffmpeg -hide_banner -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
