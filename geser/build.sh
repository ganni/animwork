#!/bin/bash
# ./build.sh compile -> only compiles the picture engine | ./build.sh sound -> only the sound | ./build.sh -> the whole film
set -e; cd "$(dirname "$0")"; mkdir -p seg st web full page board snd; N=${WORKERS:-$( (nproc || sysctl -n hw.ncpu) 2>/dev/null | head -1)}; export OMP_NUM_THREADS=1      # one worker per core (WORKERS=2 ./build.sh for fewer)
[ post.so -nt post.c ] || gcc -O3 -march=native -ffast-math -shared -fPIC post.c -o post.so -lm || cc -O3 -ffast-math -shared -fPIC post.c -o post.so -lm
[ "$1" = compile ] && exit; python3 times.py
if [ ! -f snd/mix.wav ] || [ "$1" = sound ]; then (cd snd; [ -f music.npy ] || python3 music.py; python3 fx.py; python3 mix.py > mix.log); fi
[ "$1" = sound ] && exit
rm -f seg/*.part.mp4; python3 make.py mark; for i in $(seq "$N"); do python3 make.py all & done; wait
python3 pack.py enc; python3 pack.py join
