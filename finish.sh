#!/bin/bash
# usage: finish.sh ep1_hi ...   Joins scenes and sound into final/<tag>.mp4
cd "$(dirname "$0")"; mkdir -p final
for T in "$@"; do export EP=${T%_*} CL=${T#*_}
python3 -c "from story import SC;print('\n'.join(f\"file 'out/$T/{s}.mp4'\" for s in SC))" > list_$T.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list_$T.txt -c copy out/$T/v.mp4 || exit 1
eval $(ffmpeg -hide_banner -i aud/$T.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p' | python3 -c "import json,sys;d=json.load(sys.stdin);print('I=%s TP=%s L=%s H=%s G=%s'%(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset']))")
ffmpeg -y -loglevel error -i out/$T/v.mp4 -i aud/$T.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$I:measured_TP=$TP:measured_LRA=$L:measured_thresh=$H:offset=$G,aresample=48000" -c:a aac -b:a 192k -movflags +faststart final/$T.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 final/$T.mp4 | sed "s/^/$T /"
V=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 final/$T.mp4) A=$(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 final/$T.mp4); echo "picture $V sound $A"
done
