#!/bin/zsh
# Episode 1, scene 10, "The mother", with its middle on the vase: the finished 3D frames, the vase between them, sound, and subtitles that can be
# switched on. The all-3D scene (renders/iliad/mother/mother_dev.mp4) is not touched.
#
#   zsh iliad/test/mother/make.sh OUT.mp4 WIDTH
#   first:  node iliad/ep1/voice.mjs 10, node iliad/test/mother/build.mjs --export, and iliad/vase3d/film.py --film mother
set -e
ROOT=${0:A:h:h:h:h}
R=$ROOT/renders/iliad/mother V=$ROOT/renders/iliad/mother/vase F=$ROOT/renders/iliad/mother/final
OUT=$1 W=$2 H=$(( $2 * 9 / 16 )) SRT=${1:r}.srt
PY=(/Applications/Blender.app/Contents/Resources/*/python/bin/python3*(N))
S=$V SAID=$ROOT/renders/iliad/ep1/voice/s10            # S: where its sound is; the pictures are the same in every reading
if [[ -n $ILIAD ]]; then S=$ILIAD/mother/vase SAID=$ROOT/renders/iliad/ep1/voice/performed/s10; mkdir -p $ILIAD/ep1/voice; cp $SAID.wav $SAID.json $ILIAD/ep1/voice/; fi
$PY[1] $ROOT/scripts/iliad/mother_vase_sound.py
$PY[1] $ROOT/iliad/test/subtitles.py $SRT --only $SAID

# The 3D frames before and after the vase (build.mjs: IN 606, LAST 2075). Of the shots after it: he sits (21 frames), the hollow fills (77),
# and the end of the wide one, whose last picture is the first of scene 11 (55)
list() { for n in {$2..$3}; do f=$F/$1/${(l:4::0:)n}.png; [[ -e $f ]] || { echo "missing: $f" >&2; exit 1 }; print -r -- "file '$f'"; print "duration 0.0416667"; done }
{ list 01_wide 1 252; list 02_near 253 442; list 03_sea 443 583; list 04_near 584 606 } > $V/before.txt
{ list 07_near 1681 1701; list 09_hollow 1861 1937; list 10_wide 1962 2016 } > $V/after.txt
CURVE="fps=24,format=gbrp,curves=all='0/0 0.20/0.135 0.45/0.43 0.70/0.755 0.88/0.94 1/1',scale=${W}:${H}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1"      # (the contrast of mother_render.sh)
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i $V/before.txt -i $V/mother_3d.mp4 -f concat -safe 0 -i $V/after.txt -i $S/mother_sound_mix.wav -i $SRT -filter_complex \
  "[0:v]$CURVE,trim=end_frame=606,setpts=N/24/TB[a];[1:v]scale=${W}:${H}:flags=area:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p,setsar=1,trim=end_frame=1469,setpts=N/24/TB[b];[2:v]$CURVE,trim=end_frame=153,setpts=N/24/TB[c];[a][b][c]concat=n=3:v=1[v]" \
  -map "[v]" -map 3:a -map 4:s -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 title=English -disposition:s:0 0 -metadata:s:a:0 language=eng -r 24 \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 224k -movflags +faststart $OUT
echo $OUT
