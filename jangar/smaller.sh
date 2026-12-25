#!/bin/sh
# Makes jangar-small.mp4 (about 520 MB) from the finished parts in seg/. Run build.sh first.
set -e
cd "$(dirname "$0")"
mkdir -p seg2
python3 -c "from film import NAMES; print('\n'.join(NAMES))" > names.txt
xargs -P4 -I{} sh -c '[ -f seg2/{}.mp4 ] || { ffmpeg -v error -y -i seg/{}.mp4 -an -c:v libx264 -threads 1 -preset fast -crf 22 -maxrate 6000k -bufsize 12M -g 120 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -video_track_timescale 60000 -map_metadata -1 seg2/{}.part.mp4 && mv seg2/{}.part.mp4 seg2/{}.mp4; }' < names.txt
sed "s#^#file 'seg2/#; s#\$#.mp4'#" names.txt > l2.txt
ffmpeg -v error -y -f concat -safe 0 -i l2.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart jangar-small.mp4
