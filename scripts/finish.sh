#!/bin/zsh
# Grade, title, score and encode the final film from renders/vase/v_####.png and out/score.wav.
set -euo pipefail
cd "$(dirname "$0")/.."

FONT="/System/Library/Fonts/Supplemental/Georgia.ttf"
ITAL="/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
T=out/text
INK="0xEFE3CC"

# alpha ramps: fade(in_start, in_end, out_start, out_end)
fade() { echo "if(lt(t,$1),0,if(lt(t,$2),(t-$1)/($2-$1),if(lt(t,$3),1,if(lt(t,$4),($4-t)/($4-$3),0))))"; }
TITLE_A=$(fade 0.7 1.7 3.4 4.2)        # gone before the camera brings the vase to centre
SUB_A=$(fade 1.2 2.2 3.4 4.2)
Q_A=$(fade 25.0 26.2 28.6 29.4)
Q2_A=$(fade 25.8 27.0 28.6 29.4)

ffmpeg -y -loglevel warning -stats -framerate 24 -i renders/vase/v_%04d.png -i out/score.wav -filter_complex "
[0:v]format=gbrp,split[a][b];
[b]gblur=sigma=22,curves=all='0/0 0.55/0.1 1/1'[glow];
[a][glow]blend=all_mode=screen:all_opacity=0.22,format=yuv420p,
vignette=angle=PI/4.6,
noise=alls=4:allf=t+u,
drawtext=fontfile='$ITAL':textfile=$T/title.txt:fontsize=62:fontcolor=$INK:x=w*0.055:y=h*0.36:alpha='$TITLE_A',
drawtext=fontfile='$FONT':textfile=$T/greek.txt:fontsize=22:fontcolor=$INK@0.8:x=w*0.057:y=h*0.36+86:alpha='$SUB_A',
drawtext=fontfile='$FONT':textfile=$T/sub.txt:fontsize=18:fontcolor=$INK@0.65:x=w*0.057:y=h*0.36+124:alpha='$SUB_A',
drawtext=fontfile='$FONT':textfile=$T/q_greek.txt:fontsize=30:fontcolor=$INK@0.85:x=w*0.077:y=h*0.36:alpha='$Q_A',
drawtext=fontfile='$ITAL':textfile=$T/q1.txt:fontsize=40:fontcolor=$INK:x=w*0.075:y=h*0.36+56:alpha='$Q_A',
drawtext=fontfile='$ITAL':textfile=$T/q2.txt:fontsize=40:fontcolor=$INK:x=w*0.075:y=h*0.36+108:alpha='$Q2_A',
drawtext=fontfile='$FONT':textfile=$T/q_cite.txt:fontsize=16:fontcolor=$INK@0.6:x=w*0.077:y=h*0.36+176:alpha='$Q2_A',
fade=t=in:st=0:d=1.0,fade=t=out:st=29.0:d=1.0[v]" \
  -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 192k -shortest out/iliad_hector_andromache.mp4

ffmpeg -y -loglevel warning -i out/iliad_hector_andromache.mp4 -vf scale=1280:-2 -c:v libx264 -crf 20 \
  -preset slow -c:a aac -b:a 160k -movflags +faststart out/iliad_hector_andromache_720p.mp4
ls -la out/*.mp4
