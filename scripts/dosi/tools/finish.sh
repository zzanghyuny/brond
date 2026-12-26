#!/bin/bash
# finish.sh <ep> <wd> <name>
ep=$1; wd=/home/claude/work/$2; nm=$3; o=/tmp/fin_$2; mkdir -p $o
until grep -q DONE $wd/shorts.log 2>/dev/null; do sleep 15; done
f=$wd/out_LONG/$nm-youtube.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $f
for t in 10 30 50 70 90 110 130 150 170; do ffmpeg -v error -y -ss $t -i $f -frames:v 1 -vf scale=480:-1 $o/l$t.jpg; done
ffmpeg -v error -y $(for t in 10 30 50 70 90 110 130 150 170; do echo -i $o/l$t.jpg; done) -filter_complex "xstack=inputs=9:layout=0_0|w0_0|w0+w0_0|0_h0|w0_h0|w0+w0_h0|0_h0+h0|w0_h0+h0|w0+w0_h0+h0" $o/long.jpg
i=0; for s in 1 2 3; do g=$wd/out_S$s/$nm-shorts-$s.mp4; echo S$s $(ffprobe -v error -show_entries format=duration -of csv=p=0 $g); for t in 3 9 15; do ffmpeg -v error -y -ss $t -i $g -frames:v 1 -vf scale=240:-1 $o/s$i.jpg; i=$((i+1)); done; done
ffmpeg -v error -y $(for k in 0 1 2 3 4 5 6 7 8; do echo -i $o/s$k.jpg; done) -filter_complex hstack=inputs=9 $o/sh.jpg
cd /home/claude/brond/scripts/dosi && python3 lib/thumbs.py $ep >/dev/null 2>&1; python3 lib/make_meta.py $ep >/dev/null 2>&1; python3 /home/claude/work/fixmeta.py $ep >/dev/null 2>&1
cd $wd/thumb; ffmpeg -v error -y -i $nm-youtube-thumbnail.jpg -i $nm-youtube-thumbnail-B.jpg -i $nm-youtube-thumbnail-C.jpg -i $nm-shorts-1-thumbnail.jpg -i $nm-shorts-2-thumbnail.jpg -i $nm-shorts-3-thumbnail.jpg -filter_complex "[0]scale=480:-1[a];[1]scale=480:-1[b];[2]scale=480:-1[c];[a][b][c]vstack=3[v];[3]scale=-1:270[d];[4]scale=-1:270[e];[5]scale=-1:270[f];[d][e][f]vstack=3[w];[v][w]hstack" $o/th.jpg 2>&1|tail -1
cd /home/claude/brond/scripts/dosi && python3 /home/claude/work/package6.py $ep 2>&1|tail -1
rm -f $wd/out_LONG/scene_* $wd/out_S*/scene_*
