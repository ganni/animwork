#!/bin/zsh
# Cut, grade, caption and score the 3D farewell film from renders/anim/shot_XX/####.png.
#   scripts/cast/finish.sh            (needs out/farewell_fx.wav from scripts/cast/fx.py)
# Music: Sad Duduk by Ashot Danielyan (Pixabay), the track the Iliad series already uses: its opening runs
# straight under shots 1-11 (its strong stretch 31-41 s lands on the lift), then a 2 s crossfade, 8.5 s before
# the last shot ends, into the track's own ending from 200 s, which dies away under the end card.
# Shot lengths are read from the rendered frames.
set -euo pipefail
cd "$(dirname "$0")/../.."

MUSIC=~/codes/bookish/gilgamesh/assets/_music/ashot_danielyan-sad-duduk-middle-eastern-ambient-soundtrack-231102.mp3
FONTS=~/codes/bookish/tools/fonts
T=out/text3d
INK="0xF1E6D2"
OUT=out/hector_andromache_3d.mp4
frames=0
for i in $(seq -f %02g 1 12); do frames=$((frames + $(ls renders/anim/shot_$i/*.png | wc -l))); done
END=$((frames / 24.0))          # last frame of shot 12
TOTAL=$((END + 5.0))
CUT=$((END - 6.5))              # where the music leaves its opening run for its own ending

fade() { echo "if(lt(t,$1),0,if(lt(t,$2),(t-$1)/($2-$1),if(lt(t,$3),1,if(lt(t,$4),($4-t)/($4-$3),0))))"; }
CAP_A=$(fade $((END + 0.7)) $((END + 1.7)) $((TOTAL - 1.4)) $((TOTAL - 0.4)))
SUB_A=$(fade $((END + 1.2)) $((END + 2.2)) $((TOTAL - 1.4)) $((TOTAL - 0.4)))

inputs=()
chain=""
for i in {01..12}; do
  inputs+=(-framerate 24 -i renders/anim/shot_$i/%04d.png)
  chain+="[$((10#$i - 1)):v]"
done

ffmpeg -y -loglevel warning -stats "${inputs[@]}" -i "$MUSIC" -i out/farewell_fx.wav -filter_complex "
${chain}concat=n=12:v=1:a=0,format=gbrp,split[a][b];
[b]gblur=sigma=18,curves=all='0/0 0.6/0.08 1/1'[glow];
[a][glow]blend=all_mode=screen:all_opacity=0.16,format=yuv420p,
vignette=angle=PI/5,
noise=alls=3:allf=t+u,
fade=t=in:st=0:d=1.0,fade=t=out:st=$((END - 1.2)):d=1.2,
tpad=stop_mode=add:stop_duration=$((TOTAL - END)):color=black,
drawtext=fontfile=$FONTS/Forum.ttf:textfile=$T/title.txt:fontsize=58:fontcolor=$INK:x=(w-tw)/2:y=h*0.43:alpha='$CAP_A',
drawtext=fontfile=$FONTS/AlegreyaSans.ttf:textfile=$T/sub.txt:fontsize=20:fontcolor=$INK@0.7:x=(w-tw)/2:y=h*0.43+84:alpha='$SUB_A'[v];
[12:a]atrim=0:$CUT,asetpts=PTS-STARTPTS[m1];
[12:a]atrim=200:217,asetpts=PTS-STARTPTS[m2];
[m1][m2]acrossfade=d=2:c1=tri:c2=tri,volume=0.85[mus];
[13:a]volume=0.9[fx];
[mus][fx]amix=inputs=2:normalize=0,atrim=0:$TOTAL,afade=t=in:d=0.8,afade=t=out:st=$((TOTAL - 1.5)):d=1.5,
alimiter=limit=0.9[aud]" \
  -map "[v]" -map "[aud]" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 192k -t $TOTAL $OUT

ls -la $OUT
