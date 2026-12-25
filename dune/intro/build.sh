#!/bin/sh
# ./build.sh            renders all ten clips to out/
# ./build.sh open worm  renders only those
set -e
cd "$(dirname "$0")"; mkdir -p out
# OpenMP is optional (Apple's compiler does not have it)
cc -O3 -march=native -ffast-math -fopenmp -shared -fPIC k.c -o k.so -lm 2>/dev/null || cc -O3 -ffast-math -shared -fPIC k.c -o k.so -lm
[ "$1" = compile ] && exit 0
[ $# -gt 0 ] || set -- open spice houses fall desert fremen worm throne cost title
python3 render.py "$@"
