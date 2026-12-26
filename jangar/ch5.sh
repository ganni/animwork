#!/bin/bash
# Sanal's chapter (V, e1 to e8) at half size: the pictures, the sound, one clip.   About four minutes on this Mac.
#   ./ch5.sh                 everything
#   ./ch5.sh e2 e8           draws only these scenes again, then the sound and the clip
#   Work files and the clip go to ../renders/jangar/ (not in git). The voice lines in ch5_voice/ come from ch5_voice.mjs.
set -e
cd "$(dirname "$0")"
PY=${PY:-$HOME/codes/vase3d-test/venv/bin/python}; OUT=${OUT:-$(cd .. && pwd)/renders/jangar}; W=$OUT/ch5_parts; ALL="e1 e2 e3 e4 e5 e5b e6 e7 e7b e8"
mkdir -p "$W" cache; [ -f k.so ] || ./build.sh compile
# ---- the pictures: each scene in parts, six at a time
: > "$W/jobs"; : > "$W/err.txt"
for s in ${@:-$ALL}; do case $s in e5|e8) n=6;; e3|e6) n=5;; e4|e7) n=4;; *) n=3;; esac; rm -f "$W/${s}"_*.mp4; for ((i=0;i<n;i++)); do echo "$s $i $n" >> "$W/jobs"; done; done
export PY W; xargs -P 6 -L 1 sh -c 'nice -n 5 "$PY" $0.py part $1 $2 "$W/$0_$1.mp4" 2>> "$W/err.txt"' < "$W/jobs" || { tail -5 "$W/err.txt"; exit 1; }
# ---- the sound
[ "$OUT/e6_mix.wav" -nt e6_sound.py ] && [ "$OUT/e6_mix.wav" -nt "$OUT/ch5_voice/e6a.wav" ] || "$PY" e6_sound.py "$OUT/ch5_voice" "$OUT/e6_mix.wav"
"$PY" ch5_sound.py "$OUT/ch5_voice" "$OUT/e6_mix.wav" "$OUT/ch5_mix.wav"
# ---- one clip, at -16 LUFS
: > "$W/list.txt"; for s in $ALL; do for ((i=0;i<8;i++)); do [ -f "$W/${s}_$i.mp4" ] && echo "file '${s}_$i.mp4'" >> "$W/list.txt" || true; done; done
I=$(ffmpeg -hide_banner -nostats -i "$OUT/ch5_mix.wav" -af ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1 | awk '{print $2}'); G=$(echo "-16 - ($I) + 0.1" | bc -l)
ffmpeg -loglevel error -y -f concat -safe 0 -i "$W/list.txt" -i "$OUT/ch5_mix.wav" -c:v copy -af "volume=${G}dB,alimiter=limit=0.77:level=false:attack=3:release=60" -c:a aac -b:a 192k -ar 48000 -shortest "$OUT/ch5_sanal_dev.mp4"
ffmpeg -hide_banner -nostats -i "$OUT/ch5_sanal_dev.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/ch5_sanal_dev.mp4"
