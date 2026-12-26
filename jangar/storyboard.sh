#!/bin/sh
# Redraws the storyboard in storyboard/ from the scenes. Run ./build.sh compile first.
#   ./storyboard.sh          everything
#   ./storyboard.sh a1,b4    only these scenes
set -e
cd "$(dirname "$0")"
mkdir -p board cache storyboard
python3 board.py $1
if [ -z "$1" ]; then
  python3 faces.py storyboard/faces.jpg
  python3 moods.py
  python3 poster.py storyboard/people.jpg
fi
python3 storyboard.py
