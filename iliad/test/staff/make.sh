#!/bin/zsh
# Episode 1, scene 8, "The staff", by itself: picture, sound, and subtitles that can be switched on.
#
#   zsh iliad/test/staff/make.sh OUT.mp4 WIDTH
#   first:  node iliad/ep1/voice.mjs 8, node iliad/test/staff/build.mjs --render, and iliad/vase3d/film.py --film staff
set -e
ROOT=${0:A:h:h:h:h}
R=${ILIAD:-$ROOT/renders/iliad}/staff V=$ROOT/renders/iliad/ep1/voice/s8; [[ -n $ILIAD ]] && V=$ROOT/renders/iliad/ep1/voice/performed/s8
OUT=$1 W=$2 H=$(( $2 * 9 / 16 )) SRT=${1:r}.srt
PY=(/Applications/Blender.app/Contents/Resources/*/python/bin/python3*(N))
$PY[1] $ROOT/scripts/iliad/staff_sound.py
$PY[1] $ROOT/iliad/test/subtitles.py $SRT --only $V
ffmpeg -hide_banner -loglevel error -y -i $R/staff_3d.mp4 -i $R/staff_sound_mix.wav -i $SRT \
  -vf "scale=${W}:${H}:flags=area:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p,setsar=1" -map 0:v -map 1:a -map 2:s \
  -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 title=English -disposition:s:0 0 -metadata:s:a:0 language=eng \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 224k -movflags +faststart $OUT
echo $OUT
