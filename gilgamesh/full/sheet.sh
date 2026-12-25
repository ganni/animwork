# sheet.sh out cols files...
o=$1;c=$2;shift 2;n=$#;a="";f="";i=0;for x in "$@";do a="$a -i $x";f="$f[$i]scale=960:540[s$i];";i=$((i+1));done
l="";for((k=0;k<n;k++));do l="$l[s$k]";done;y="";for((k=0;k<n;k++));do y="$y$((960*(k%c)))_$((540*(k/c)))|";done
ffmpeg -v error -y $a -filter_complex "$f${l}xstack=inputs=$n:layout=${y%|}" -q:v 3 $o
