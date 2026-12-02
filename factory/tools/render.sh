#!/bin/bash
# render.sh scene.py  -> frames/ in two parallel halves (uses TIMELINE=timeline.json)
SCENE=$1; NF=$(python3 -c "import json;print(json.load(open('timeline.json'))['frames'])")
H=$((NF/2)); mkdir -p frames
TIMELINE=timeline.json FACTORY=$FACTORY python3 $SCENE -- 1.0 $PWD/frames/f_ 0 $((H-1)) > r1.log 2>&1 &
TIMELINE=timeline.json FACTORY=$FACTORY python3 $SCENE -- 1.0 $PWD/frames/f_ $H $((NF-1)) > r2.log 2>&1 &
wait; ls frames | wc -l
