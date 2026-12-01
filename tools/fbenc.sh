#!/bin/bash
# fbenc.sh in.mp4 out.mp4 : 2-pass x264 to fit under 3.5 MB for Chrome upload cap
in=$1; out=$2
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
tot=$(python3 -c "print(int(3.45e6*8/$d/1000))"); v=$((tot-96))
ffmpeg -y -v error -i "$in" -c:v libx264 -preset slow -b:v ${v}k -maxrate $((v*2))k -bufsize $((v*2))k -pass 1 -passlogfile /tmp/p_$$ -an -f mp4 /dev/null
ffmpeg -y -v error -i "$in" -c:v libx264 -preset slow -b:v ${v}k -maxrate $((v*2))k -bufsize $((v*2))k -pass 2 -passlogfile /tmp/p_$$ -c:a aac -b:a 96k -movflags +faststart "$out"
s=$(stat -c%s "$out"); q=$(ffmpeg -i "$out" -i "$in" -lavfi "[0:v][1:v]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*")
echo "$out $s bytes v=${v}k $q"
