# dense.sh <mp4> <out> : 5초마다 한 장
ffmpeg -v error -y -i $1 -vf "fps=1/4.6,scale=384:-1,tile=7x7" -frames:v 1 -q:v 3 $2
