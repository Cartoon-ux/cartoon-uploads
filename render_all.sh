#!/bin/bash
# usage: render_all.sh ep1_hi ep1_pa ...   Renders every scene of each film, two at a time. Finished scenes are kept.
cd "$(dirname "$0")"; mkdir -p log
for T in "$@"; do export EP=${T%_*} CL=${T#*_}
python3 -c "from story import SC;print('\n'.join(SC))" | xargs -P2 -I{} sh -c '[ -s out/$EP"_"$CL/{}.mp4 ] || python3 render.py film {} >log/$EP"_"$CL"_"{}.txt 2>&1 || echo "FAILED $EP $CL {}"'
echo "DONE $T"; done
