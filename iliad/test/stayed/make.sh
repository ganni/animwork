#!/bin/zsh
# Episode 1, scene 15, "The one who stayed", by itself: picture (which goes black at the end), sound, and subtitles that can be switched on.
#
#   zsh iliad/test/stayed/make.sh OUT.mp4 WIDTH
#   first:  node iliad/ep1/voice.mjs 15, node iliad/test/stayed/build.mjs --export, and iliad/vase3d/film.py --film stayed
set -e
ROOT=${0:A:h:h:h:h}
R=${ILIAD:-$ROOT/renders/iliad}/stayed V=$ROOT/renders/iliad/ep1/voice/s15; [[ -n $ILIAD ]] && V=$ROOT/renders/iliad/ep1/voice/performed/s15
DARK=$(( $(ffprobe -v error -show_entries format=duration -of csv=p=0 $R/stayed_3d.mp4) - 1.875 ))       # when it begins to go black
OUT=$1 W=$2 H=$(( $2 * 9 / 16 )) SRT=${1:r}.srt
PY=(/Applications/Blender.app/Contents/Resources/*/python/bin/python3*(N))
$PY[1] $ROOT/scripts/iliad/stayed_sound.py
$PY[1] $ROOT/iliad/test/subtitles.py $SRT --only $V
ffmpeg -hide_banner -loglevel error -y -i $R/stayed_3d.mp4 -i $R/stayed_sound_mix.wav -i $SRT \
  -vf "scale=${W}:${H}:flags=area:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv,fade=t=out:st=${DARK}:d=1.35,format=yuv420p,setsar=1" -map 0:v -map 1:a -map 2:s \
  -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 title=English -disposition:s:0 0 -metadata:s:a:0 language=eng \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 224k -movflags +faststart $OUT
echo $OUT
