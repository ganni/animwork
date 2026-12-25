#!/bin/sh
# Builds the whole film from source. Run it again to continue where it stopped.
set -e
cd "$(dirname "$0")"
mkdir -p seg page out
# OpenMP is optional (Apple's compiler does not have it)
cc -O3 -march=native -ffast-math -fopenmp -shared -fPIC k.c -o k.so -lm 2>/dev/null || cc -O3 -ffast-math -shared -fPIC k.c -o k.so -lm
[ "$1" = "compile" ] && exit 0
rm -f seg/*.lock seg/*.part.mp4
export OMP_NUM_THREADS=1 MALLOC_MMAP_THRESHOLD_=4000000000 MALLOC_TRIM_THRESHOLD_=8000000000 MALLOC_TOP_PAD_=200000000
for i in 0 1 2 3; do python3 make.py $i 4 & done; wait
[ -f score.wav ] || python3 music.py
python3 master.py
python3 pack.py
