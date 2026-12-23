#!/bin/zsh
# Makes the 3D vase ready: its shape, the renderer and the fixed ornament, in renders/iliad/vase3d/ (not in git).
#   zsh iliad/vase3d/build.sh          needs libomp (Homebrew), and the Python of ~/codes/vase3d-test (numpy, scipy, opencv)
set -e
HERE=${0:A:h} OUT=${0:A:h:h:h}/renders/iliad/vase3d PY=${PY:-$HOME/codes/vase3d-test/venv/bin/python}
mkdir -p $OUT && cd $OUT
$PY $HERE/profile.py > /dev/null
clang -O3 -ffast-math -march=native -shared -fPIC -Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include -L/opt/homebrew/opt/libomp/lib -lomp $HERE/vase.c -o clay.new.so
mv clay.new.so clay.so                  # (a film that is being made goes on with the old one)
node $HERE/unroll.mjs ornament ornament 1382.3
