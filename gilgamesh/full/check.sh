# check.sh out scene:time...  -> contact sheet, 3 across
o=$1;shift;node shot.mjs 1280 k "$@"|grep -v '^[a-z]*:[0-9.]* [0-9]*$';f="";i=0;for s in "$@";do f="$f k_$i.jpg";i=$((i+1));done;bash sheet.sh $o 3 $f
