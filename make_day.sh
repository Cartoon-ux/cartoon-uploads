#!/bin/bash
# usage: make_day.sh ep3 ep4    Records, mixes, renders and finishes 2 stories x 3 languages + 6 Shorts into final/.
# About 2.5 to 3.5 hours on 2 cores. Safe to run again: finished pieces are kept. Watch log/day.txt.
cd "$(dirname "$0")"; mkdir -p log final
for E in "$@"; do for L in en hi pa; do T=${E}_$L; export EP=$E CL=$L
  [ -s ws_$T.txt ] || python3 tts.py >log/tts_$T.txt 2>&1 || echo "FAILED voices $T"
done; done
for E in "$@"; do for L in en hi pa; do T=${E}_$L; export EP=$E CL=$L
  [ -s aud/$T.wav ] || python3 audio.py >log/aud_$T.txt 2>&1 || echo "FAILED sound $T"
  [ -n "$SHORTS" ] && [ "$SHORTS" != "$E" ] || [ -s final/${T}_short.mp4 ] || VERT=1 python3 shorts.py >log/short_$T.txt 2>&1 || echo "FAILED short $T"
  python3 thumb.py >/dev/null 2>&1 || echo "FAILED thumb $T"
  bash render_all.sh $T; [ -s final/$T.mp4 ] || bash finish.sh $T
done; done; echo ALLDONE
