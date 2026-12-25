mkdir -p clips2
# encode every scene whose frames are all there
for s in shamhat:546 ninsun:546 ishtar:546 bull:546 decree:546 statue:546 gate:546 siduri:546 flood:546 sleep:576 dive:546; do n=${s%:*};c=${s#*:}
[ -f clips2/$n.mp4 ] && continue; [ $(ls fr/$n 2>/dev/null|wc -l) -ge $c ] || continue
ffmpeg -v error -y -framerate 60 -i fr/$n/%04d.jpg -vf "eq=gamma=1.13:contrast=1.07:saturation=1.02,colorbalance=rm=.035:gm=-.018:bm=.025,scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 19 -maxrate 22M -bufsize 30M -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -map_metadata -1 clips2/tmp_$n.mp4 && mv clips2/tmp_$n.mp4 clips2/$n.mp4 && ls -la clips2/$n.mp4;done
