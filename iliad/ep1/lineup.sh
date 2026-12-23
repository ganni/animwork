#!/bin/zsh
# The people of people.js and people_fine.js side by side (lineup.js), as one picture.
#
#   iliad/ep1/lineup.sh                              renders/iliad/ep1/people_lineup.png, everyone
#   iliad/ep1/lineup.sh OUT.png achilles,helen       up to five of them, large
set -e
ROOT=${0:A:h:h:h} KIT=/Users/suren/codes/bookish/the-iliad/motion
OUT=${1:-$ROOT/renders/iliad/ep1/people_lineup.png}
DIR=$(mktemp -d)
{ cat $KIT/shared.js $KIT/books.js $ROOT/iliad/ep1/people.js $ROOT/iliad/ep1/people_fine.js $ROOT/iliad/ep1/cast.js; [[ -n $2 ]] && print "window.SHOW = '$2'.split(',');" || true } > $DIR/shared.js
cp $KIT/base.css $ROOT/iliad/ep1/lineup.js $DIR/
node -e 'const fs = require("fs"), s = JSON.parse(fs.readFileSync(process.argv[1])); delete s.about; s.scenes = [{ id: "lineup", name: "lineup", dur: 1, file: "lineup.js" }]; fs.writeFileSync(process.argv[2], JSON.stringify(s))' $KIT/books.json $DIR/scenes.json
node /Users/suren/codes/bookish/tools-js/motion_render.mjs $DIR --still 0.5 $OUT & P=$!
for i in {1..60}; do sleep 0.5; kill -0 $P 2>/dev/null || break; done                     # (Chrome sometimes never quits)
kill $P 2>/dev/null || true
