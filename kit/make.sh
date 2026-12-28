#!/bin/bash
# bash ../../kit/make.sh 1   (run in a story folder; writes Part_1.mp4)
set -e
export EP=$1 PYTHONPATH="$(cd "$(dirname "$0")" && pwd)"; K=$PYTHONPATH
python3 $K/snd.py; N=$(python3 -c "import comp;print(comp.N)"); h=$((N/2)); rm -f a$EP.mp4 b$EP.mp4
python3 $K/comp.py 0 $h a$EP.mp4 & python3 $K/comp.py $h $N b$EP.mp4 & wait
printf "file a$EP.mp4\nfile b$EP.mp4\n" > l$EP.txt
ffmpeg -y -loglevel error -f concat -i l$EP.txt -i mix$EP.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart new$EP.mp4
mv new$EP.mp4 Part_$EP.mp4; rm -f a$EP.mp4 b$EP.mp4 l$EP.txt
ffprobe -v error -show_entries format=duration,size:stream=codec_name,nb_frames -of compact Part_$EP.mp4
