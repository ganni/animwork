#!/bin/sh
# Builds the whole film from source. Run it again to continue where it stopped.
#   ./build.sh          everything
#   ./build.sh compile  only prepare, for looking at stills
set -e
cd "$(dirname "$0")"
mkdir -p seg cache page board
cc -O3 -march=native -ffast-math -shared -fPIC k.c -o k.so -lm 2>/dev/null || cc -O3 -ffast-math -shared -fPIC k.c -o k.so -lm
[ "$1" = "compile" ] && exit 0
rm -f seg/*.lock seg/*.part.mp4
for i in 1 2 3 4; do python3 make.py all & done; wait
[ -f score.wav ] || python3 score.py
python3 mix.py
python3 pack.py
