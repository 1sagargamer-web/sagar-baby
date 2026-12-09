#!/bin/bash
# usage: mix_money.sh <raw_video> <sfx.wav> <music.wav> <out.wav> [target -14] [sfx_db -9] [music_db -20]
# voice (highpass+compressor) + music (ducked under the voice by sidechain) + SFX; loudness to target (stereo) + limiter.
set -e
RAW="$1"; SFX="$2"; MUS="$3"; OUT="$4"; T="${5:--14}"; SDB="${6:--9}"; MDB="${7:--20}"
F="[0:a]highpass=f=80,acompressor=threshold=-21dB:ratio=3:attack=5:release=90:makeup=3,pan=stereo|c0=c0|c1=c0,volume=-8dB,asplit=2[v][vs];[2:a]aresample=48000,volume=${MDB}dB[m0];[m0][vs]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=350[m];[1:a]volume=${SDB}dB[s];[v][m][s]amix=inputs=3:normalize=0:duration=first[o]"
TMP=$(mktemp -d)
ffmpeg -v error -y -i "$RAW" -i "$SFX" -i "$MUS" -filter_complex "$F" -map "[o]" -ar 48000 -c:a pcm_f32le "$TMP/pre.wav"
I=$(ffmpeg -hide_banner -nostats -i "$TMP/pre.wav" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
G=$(python3 -c "print(round($T - ($I),2))")
echo "pre $I LUFS gain $G"
ffmpeg -v error -y -i "$TMP/pre.wav" -af "volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled" -ar 48000 -c:a pcm_s16le "$OUT"
ffmpeg -hide_banner -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
