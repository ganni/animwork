# joins the pieces in film order and encodes the film: storm and close-ups with loose paint get more room
cd /home/claude/g; ls seg4/[0-9]*.mp4 | sort | sed "s/.*/file '&'/" > s4.txt
ffmpeg -v error -y -f concat -safe 0 -i s4.txt -c copy join8.mp4; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 join8.mp4
E="-an -c:v libx264 -preset medium -tune grain -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -x264-params open-gop=0"
cut(){ ffmpeg -v error -y -i join8.mp4 -vf "trim=start_frame=$1:end_frame=$2,setpts=PTS-STARTPTS" $E -crf $3 -maxrate $4M -bufsize $5M $6; }
cut 0 4640 18 24 40 sA.mp4; cut 4640 4920 17 62 80 sB.mp4; cut 4920 99999 18 24 40 sC.mp4
printf "file 'sA.mp4'\nfile 'sB.mp4'\nfile 'sC.mp4'\n" > s3.txt
ffmpeg -v error -y -f concat -safe 0 -i s3.txt -i score.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart -map_metadata -1 final8.mp4 && ls -la final8.mp4
