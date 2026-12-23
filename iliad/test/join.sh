#!/bin/zsh
# Episode 1, scenes 3 and 4, as one film: "The father" on the vase, and "The shore".
#
#   iliad/test/join.sh OUT.mp4 WIDTH SHORE.mp4
#   the father:  node iliad/test/father/build.mjs --render, iliad/vase3d/film.py --film father, and scripts/iliad/father_sound.py
#   the shore:   iliad/test/shore.sh (with LEAD=0, as it is unless told otherwise), at the same width
set -e
ROOT=${0:A:h:h:h}
F=$ROOT/renders/iliad/father
OUT=$1 W=$2 SHORE=$3 H=$(( $2 * 9 / 16 ))
SRT=${OUT:r}.srt              # the English subtitles: a file of their own, and a track in the film that the viewer can switch on
PY=(/Applications/Blender.app/Contents/Resources/*/python/bin/python3*(N))       # (Blender's own Python: it has numpy)
$PY[1] $ROOT/iliad/test/subtitles.py $SRT
# the shore's sound comes from its own mix, not from the film, so that it is only pressed once
ffmpeg -hide_banner -loglevel error -y -i $F/father_3d.mp4 -i $SHORE -i $F/father_sound_mix.wav -i $ROOT/renders/iliad/shore/shore_sound_mix.wav -i $SRT -filter_complex "
    [0:v]scale=${W}:${H}:flags=area:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv,fade=t=in:st=0:d=0.5,format=yuv420p,setsar=1[a];
    [1:v]format=yuv420p,setsar=1[b];
    [a][b]concat=n=2:v=1:a=0[v]; [2:a][3:a]concat=n=2:v=0:a=1[s]" \
  -map "[v]" -map "[s]" -map 4:s -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 title=English -disposition:s:0 0 -metadata:s:a:0 language=eng \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 224k -movflags +faststart $OUT
echo $OUT
