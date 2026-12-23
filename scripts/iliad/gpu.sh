#!/bin/bash
# One heavy Blender at a time: with 16 GB, two at once run out of graphics memory and both fail (2026-12-23).
#   scripts/iliad/gpu.sh COMMAND ...      waits until the graphics card is free, runs the command, gives it back
# Whoever has waited longest is next. A long render should be cut into pieces of a few minutes, each run through this.
cd "$(dirname "$0")/../.." || exit 1
Q="$PWD/renders/cache/gpu_queue"; mkdir -p "$Q"
me="$Q/$(perl -MTime::HiRes=time -e 'printf "%.4f", time')_$$"
echo "$*" | cut -c1-200 > "$me"
trap 'rm -f "$me"' EXIT
trap 'exit 130' INT TERM
while :; do
  first=""
  for t in $(ls "$Q" | sort -n); do                     # a ticket whose owner is gone does not count
    if kill -0 "${t##*_}" 2>/dev/null; then first="$t"; break; else rm -f "$Q/$t"; fi
  done
  [ "$Q/$first" = "$me" ] && break
  sleep 2
done
"$@"
