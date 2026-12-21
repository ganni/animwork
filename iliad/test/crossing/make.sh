#!/bin/zsh
# The step-off of Episode 1, scene 4, assembled: the painted Chryses becomes the lit 3D man on the shore.
#
#   1. vase end frames:  node iliad/test/animatic/build.mjs --still 71.25
#                        node iliad/test/animatic/build.mjs --still-nochr 71.25
#   2. the 3D shot:      blender -b --factory-startup -P scripts/iliad/crossing.py
#   3. this:             iliad/test/crossing/make.sh   ->  iliad/test/crossing/ep1-s4-crossing.mp4
#                        and the animatic with it cut in: animatic/render/ep1-s3-4-animatic-crossing.mp4
#
# Timeline (s), at 24 fps, 6.8 s: from the vase stopping (71.3 s) to the animatic's wide shore board (78.1 s)
#   0.0-0.6  the vase frame, held
#   0.6-1.1  his painted figure goes; his 3D silhouette, in the vase's black glaze, is in its place
#   1.1-1.7  the black takes light: the matte pass (him alone, lit) over the silhouette
#   1.5-2.4  the clay goes and the evening shore comes in; he starts to walk only then (frame 56)
# The sound is the animatic's own from the start of scene 4 (silence, then the sea fading in).
set -e
ROOT=${0:A:h:h:h:h}
ANI=$ROOT/iliad/test/animatic/render
R=$ROOT/renders/iliad/crossing
OUT=${0:A:h}/ep1-s4-crossing.mp4
GLAZE=0x17110E
S4=71.3   # where scene 4 starts in the animatic's sound
S4_WIDE=78.1   # where the animatic cuts to its wide shore board: the crossing ends there
D=6.8

ffmpeg -hide_banner -loglevel error -y \
  -loop 1 -framerate 24 -t $D -i $ANI/still.png \
  -loop 1 -framerate 24 -t $D -i $ANI/still-nochr.png \
  -framerate 24 -i $R/beauty/%04d.png \
  -framerate 24 -i $R/matte/%04d.png \
  -ss $S4 -t $D -i $ANI/sound.wav \
  -filter_complex "
    [3]format=rgba,split[m1][m2];
    [m1]alphaextract[ma];
    color=c=${GLAZE}:s=1920x1080:r=24:d=${D},format=rgba[gc];
    [gc][ma]alphamerge,fade=t=in:st=0.6:d=0.5:alpha=1[sil];
    [m2]fade=t=in:st=1.1:d=0.6:alpha=1[lit];
    [0]format=rgba,fade=t=out:st=0.6:d=0.5:alpha=1[a1];
    [1]format=rgba[a0];
    [a0][a1]overlay[clay];
    [clay][sil]overlay[c1];
    [c1][lit]overlay[c2];
    [2]format=rgba,fade=t=in:st=1.5:d=0.9:alpha=1[bg];
    [c2][bg]overlay=shortest=1,format=yuv420p[v]" \
  -map "[v]" -map 4:a -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest $OUT
echo $OUT

# Cut into the animatic in place of its 71.3-78.1 boards, keeping the animatic's sound whole. The crossing
# gets the animatic's overlays, drawn as it draws them (animatic.css, Alegreya Sans): the board tag once the
# clay has gone, and the narrator's line from 73.8 s.
SAY=$(node -e 'const c=require(process.argv[1]).cues[12];console.log([c.start,c.say].join("|"))' $ROOT/iliad/test/audio/ep1-s3-4.json)
AT=$(printf "%05.2f" $(( ${SAY%%|*} - S4 )))    # ASS times are H:MM:SS.cc
DE=$(printf "%05.2f" $D)
ASS=${0:A:h}/crossing.ass
cat > $ASS <<EOF
[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Tag,Alegreya Sans,34,&H26D2E6F1,&H00000000,&H730E1117,&H730E1117,0,0,0,0,100,100,5.6,0,3,7,0,7,0,0,0,1
Style: Who,Alegreya Sans,26,&H4DD2E6F1,&H00000000,&H80000000,&H80000000,0,0,0,0,100,100,5.7,0,1,0,1.5,5,0,0,0,1
Style: Line,Alegreya Sans,41,&H00D2E6F1,&H00000000,&H60000000,&H60000000,0,0,0,0,100,100,0,0,1,0.6,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:01.50,0:00:$DE,Tag,,0,0,0,,{\\an7\\pos(55,41)\\fad(900,0)}EP 1 · 4. THE SHORE · 3D
Dialogue: 0,0:00:$AT,0:00:$DE,Who,,0,0,0,,{\\pos(960,994)}NARRATOR
Dialogue: 0,0:00:$AT,0:00:$DE,Line,,0,0,0,,{\\pos(960,1030)}${SAY#*|}
EOF
ffmpeg -hide_banner -loglevel error -y -i $ANI/ep1-s3-4-animatic.mp4 -i $OUT -filter_complex "
    [0:v]trim=end=$S4,setpts=PTS-STARTPTS,setsar=1[a];
    [1:v]fps=30,trim=end=$D,setpts=PTS-STARTPTS,subtitles=$ASS:fontsdir=/Users/suren/codes/bookish/tools/fonts,setsar=1,format=yuv420p[b];
    [0:v]trim=start=$S4_WIDE,setpts=PTS-STARTPTS,setsar=1[c];
    [a][b][c]concat=n=3:v=1:a=0[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 18 -preset medium -c:a copy $ANI/ep1-s3-4-animatic-crossing.mp4
echo $ANI/ep1-s3-4-animatic-crossing.mp4
