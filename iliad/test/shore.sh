#!/bin/zsh
# Episode 1, scene 4, "The shore", put together: the painted Chryses becomes the man on the shore, and the five shots follow.
#
#   1. the vase:   node iliad/test/father/build.mjs --clay, then iliad/vase3d/film.py --clay        (the last frame of the scene before)
#   2. the shots:  scripts/iliad/shore_shot.py (step, step --matte 60:120, walk, pray, alone) and ribbon_shot.py
#   3. the sound:  scripts/iliad/shore_sound.py
#   4. this:       iliad/test/shore.sh OUT.mp4 WIDTH STEP MATTE WALK PRAY RIBBONS ALONE
#                  STEP and MATTE are folders of frames from 0060.png on; the others folders of frames, or finished films
#
# The change, in seconds from the vase stopping (the recording's 71.3), at 24 fps:
#   0.0-0.6  the vase, held
#   0.6-1.1  the man comes over the painted figure, all in the vase's black glaze; then the painted one goes
#   1.1-1.8  the black takes light
#   1.5-2.4  the clay goes and the evening comes in; he sets out only then (2.2)
set -e
setopt extendedglob
ROOT=${0:A:h:h:h}
OUT=$1 W=$2 STEP=$3 MATTE=$4 H=$(( $2 * 9 / 16 ))
shift 4
CLAY=$ROOT/renders/iliad/father
SOUND=$ROOT/renders/iliad/shore/shore_sound_mix.wav
LEAD=${LEAD:-0}               # so many seconds more of the still vase first, to see this scene on its own (LEAD=1.2)
FADE=${FADE:-$(( LEAD + 52.6 ))}               # when it goes dark; FADE=99: never, for film.sh, where the vase comes back
D=6.7084                      # shot 1: 161 frames
IN=()
for s in $@; do               # shots 2 to 5
  if [[ -d $s ]]; then f=($s/[0-9]#.png); IN+=(-framerate 24 -start_number $(( 10#${f[1]:t:r} )) -i $s/%04d.png); else IN+=(-i $s); fi
done
ffmpeg -hide_banner -loglevel error -y \
  -loop 1 -framerate 24 -t $D -i $CLAY/clay-with-3d.png -loop 1 -framerate 24 -t $D -i $CLAY/clay-without-3d.png \
  -framerate 24 -start_number 60 -i $STEP/%04d.png -framerate 24 -start_number 60 -i $MATTE/%04d.png $IN -i $SOUND \
  -filter_complex "
    [3]format=rgba,tpad=stop_mode=clone:stop=-1,trim=end=$D,split[m1][m2];
    [m1]alphaextract[ma];
    color=c=0x17110E:s=${W}x${H}:r=24:d=$D,format=rgba[glaze];
    [glaze][ma]alphamerge,fade=t=in:st=0.6:d=0.3:alpha=1[black];
    [m2]fade=t=in:st=1.1:d=0.7:alpha=1[lit];
    [0]scale=${W}:${H}:flags=area,format=rgba,fade=t=out:st=0.78:d=0.3:alpha=1[painted];
    [1]scale=${W}:${H}:flags=area,format=rgba[clay];
    [clay][painted]overlay[c0]; [c0][black]overlay[c1]; [c1][lit]overlay[c2];
    [2]format=rgba,fade=t=in:st=1.5:d=0.9:alpha=1[shore];
    [c2][shore]overlay=shortest=1,trim=end_frame=161,setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration=$LEAD,format=yuv420p,setsar=1[s1];
    [4]format=yuv420p,setsar=1[s2]; [5]format=yuv420p,setsar=1[s3]; [6]format=yuv420p,setsar=1[s4]; [7]format=yuv420p,setsar=1[s5];
    [s1][s2][s3][s4][s5]concat=n=5:v=1:a=0,fade=t=out:st=$FADE:d=1.0,scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv[v];
    [8]adelay=${LEAD}s:all=1[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 224k -movflags +faststart $OUT
echo $OUT
