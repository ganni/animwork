#!/bin/bash
# Scene 10, all of it at half size: both layers of every shot, joined, then the film with its sound.
#   scripts/iliad/mother_render.sh [shots, in the order wanted]
# Run it again after a stop: the frames that are there are kept. To remake a shot, delete its folder first.
set -o pipefail
cd "$(dirname "$0")/../.." || exit 1
D=renders/iliad/mother; F=$D/final; mkdir -p $F
B="nice /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 3 -P scripts/iliad/mother_shot.py --"
R="scripts/iliad/gpu.sh $B"
# A layer in pieces of 30 frames, each a run of its own, so that others get the graphics card in between. When a run fails,
# its last picture is thrown away (it may be a broken one) and it is tried again, up to 6 times without any new frame.
layer() {   # name, shot, folder, other options
  local log=$F/log_$2_$1.txt left=1 tries=0 before after
  : > $log
  while [ $left -gt 0 ] && [ $tries -lt 6 ]; do
    before=$(ls $3 | grep -c "_$1.exr")
    if $R ${@:4} --layer $1 --shot $2 --out $3 --resume --most 30 >> $log 2>&1; then
      left=$(grep "^LEFT" $log | tail -1 | awk '{print $2}')
    else
      echo "FAILED, again in a minute" >> $log
      rm -f "$(ls -t $3/*_$1.exr 2>/dev/null | head -1)"
      sleep 60
    fi
    after=$(ls $3 | grep -c "_$1.exr")
    [ $after -gt $before ] && tries=0 || tries=$((tries + 1))
  done
}
names=($(python3 scripts/iliad/mother_cut.py | awk '{print $1}'))
bad=0
for n in ${@:-5 9 2 4 1 10 3 8 6 7}; do
  d=${names[$((n - 1))]}; o=$F/$d; mkdir -p $o; T=$(date +%s)
  layer base $n $o --traced --samples 24
  layer mist $n $o --samples 16
  $R --join --shot $n --out $o > $F/log_${n}_join.txt 2>&1
  want=$(python3 scripts/iliad/mother_cut.py | sed -n "${n}p" | awk '{split($NF, a, "-"); print a[2] - a[1] + 1}')
  got=$(ls $o | grep -c "^[0-9]*.png$")
  [ "$want" = "$got" ] || bad=1
  echo "$(date +%H:%M) shot $n ($d): $got of $want frames, $((($(date +%s) - T) / 60)) min, runs that failed: $(cat $F/log_${n}_*.txt | grep -c '^FAILED')"
done
[ $bad = 0 ] || { echo "some frames are missing: not joined into a film"; exit 1; }
[ $(ls -d $F/[0-9]*_* | wc -l) -eq ${#names[@]} ] || { echo "these shots are done; the others are still to make"; exit 0; }
rm -f $F/list.txt
for d in ${names[@]}; do for f in $F/$d/[0-9][0-9][0-9][0-9].png; do echo "file '$PWD/$f'"; echo "duration 0.0416667"; done; done > $F/list.txt
# more contrast, made in RGB: in YUV the grey sky went green
CV="curves=all='0/0 0.20/0.135 0.45/0.43 0.70/0.755 0.88/0.94 1/1'"
ffmpeg -y -v error -f concat -safe 0 -i $F/list.txt -i renders/iliad/ep1/sound/s10.wav -vf "fps=24,format=gbrp,$CV,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -t 84 -movflags +faststart $D/mother_dev.mp4 || exit 1
echo "FILM $(ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $D/mother_dev.mp4 | tr '\n' ' ')"
