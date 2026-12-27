#!/bin/bash
# usage: push_queue.sh <main clone>   After queue_video.py: replaces the drop box with the new videos.
# Sends videos in batches and queue.json LAST, so the uploader never sees a half-finished list.
set -e; cd "$1"; [ "$(git remote get-url origin | grep -c cartoon-uploads)" = 1 ] || { echo "wrong repository"; exit 1; }
git checkout -q --orphan fresh_$$; git rm -rqf --cached . >/dev/null 2>&1 || true
git add README.md 2>/dev/null || true; git commit -q --allow-empty -m "Drop box"; n=0; B=fresh_$$
for d in video/*; do git add "$d"; n=$((n+$(du -sm "$d" | cut -f1))); if [ $n -gt 250 ]; then git commit -qm "Videos"; for k in 1 2 3; do git push -qf origin $B:upload-parts && break; sleep 8; done; n=0; fi; done
git add queue.json; git commit -qm "Queue"; for k in 1 2 3; do git push -qf origin $B:main && break; sleep 8; done
git branch -D main 2>/dev/null; git branch -M main; git push -q origin --delete upload-parts 2>/dev/null || true
git fetch -q origin main; [ "$(git rev-parse HEAD)" = "$(git rev-parse FETCH_HEAD)" ] && echo "PUSHED $(python3 -c "import json;print(len(json.load(open('queue.json'))['videos']))") videos"
