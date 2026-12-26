#!/bin/bash
# usage: q6.sh ep  (waits for lock)
cd /home/claude/brond/scripts/dosi
E=$1; W=$2
exec 9>/home/claude/work/q6.lock; flock 9
python3 lib/render_long.py $E render > $W/render.log 2>&1
for s in S1 S2 S3; do python3 lib/render_shorts.py $E $s >> $W/shorts.log 2>&1; done
echo DONE >> $W/shorts.log
