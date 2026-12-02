#!/bin/bash
# assemble.sh out.mp4  (needs frames/, mix.wav, caps.ass, grade.txt)
G=$(cat grade.txt)
ffmpeg -v error -y -framerate 30 -start_number 0 -i frames/f_%04d.jpg -i mix.wav \
 -vf "$G,ass=caps.ass" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart tmp_out.mp4 && mv tmp_out.mp4 "$1"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"
