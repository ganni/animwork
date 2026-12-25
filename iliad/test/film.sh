#!/bin/zsh
# Episode 1, scenes 3 to 5, as one film: "The father", "The shore", "The arrows". (join.sh makes one of the first two alone.)
#
#   iliad/test/film.sh OUT.mp4 WIDTH SHORE.mp4 MATTE
#   the father:  node iliad/test/father/build.mjs --render, iliad/vase3d/film.py --film father, and scripts/iliad/father_sound.py
#   the shore:   FADE=99 iliad/test/shore.sh, at the same width
#   MATTE:       folder of frames 0876 to 0918 of the old man alone: shore_shot.py -- --shot alone --matte --frames 876:918
#   the arrows:  node iliad/test/arrows/build.mjs --render, iliad/vase3d/film.py --film arrows, and scripts/iliad/arrows_sound.py
#
# The return, in seconds from its beginning (cut.BACK, a frame of the shore; 0 in arrows.js):
#   0.0-0.5   the light drains from him, to the vase's black glaze
#   0.55-1.4  the evening goes, and the clay comes up behind him
#   1.05-1.7  under the black the painted man appears, and the black goes
set -e
ROOT=${0:A:h:h:h}
R=${ILIAD:-$ROOT/renders/iliad}
OUT=$1 W=$2 SHORE=$3 MATTE=$4 H=$(( $2 * 9 / 16 ))
END=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $R/arrows/arrows_3d.mp4)
SRT=${OUT:r}.srt
PY=(/Applications/Blender.app/Contents/Resources/*/python/bin/python3*(N))
BACK=$(cd $ROOT/scripts/iliad && $PY[1] -c "import cut; print(cut.BACK)")
AT=$(( (BACK * 1000 + 12) / 24 ))                   # the same in whole milliseconds (adelay takes no fractions)
$PY[1] $ROOT/iliad/test/subtitles.py $SRT --arrows
ffmpeg -hide_banner -loglevel error -y -i $R/father/father_3d.mp4 -i $SHORE -framerate 24 -start_number 876 -i $MATTE/%04d.png -i $R/arrows/arrows_3d.mp4 \
  -i $R/father/father_sound_mix.wav -i $R/shore/shore_sound_mix.wav -i $R/arrows/arrows_sound_mix.wav -i $SRT -filter_complex "
    [0:v]scale=${W}:${H}:flags=area:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv,fade=t=in:st=0:d=0.5,format=yuv420p,setsar=1[a];
    [1:v]split[s0][s1];
    [s0]trim=end_frame=$BACK,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[b];
    [s1]trim=start_frame=$BACK,setpts=PTS-STARTPTS,scale=in_color_matrix=bt709:in_range=tv,format=gbrap,fade=t=out:st=0.55:d=0.85:alpha=1[evening];
    [2:v]format=rgba,alphaextract[m];
    color=c=0x17110E:s=${W}x${H}:r=24:d=3,format=rgba[g]; [g][m]alphamerge=shortest=1,format=gbrap,fade=t=in:st=0:d=0.5:alpha=1,fade=t=out:st=1.35:d=0.35:alpha=1[black];
    [3:v]scale=${W}:${H}:flags=area:in_color_matrix=bt709:in_range=tv,format=gbrp[vase];
    [vase][evening]overlay=format=gbrp:eof_action=pass[c1]; [c1][black]overlay=format=gbrp:eof_action=pass,fade=t=out:st=$(( END - 0.75 )):d=0.7,
      scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[c];
    [a][b][c]concat=n=3:v=1:a=0[v];
    [6:a]adelay=${AT}:all=1[z]; [5:a][z]amix=inputs=2:duration=longest:normalize=0[y]; [4:a][y]concat=n=2:v=0:a=1[s]" \
  -map "[v]" -map "[s]" -map 7:s -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 title=English -disposition:s:0 0 -metadata:s:a:0 language=eng \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 224k -movflags +faststart $OUT
echo $OUT
