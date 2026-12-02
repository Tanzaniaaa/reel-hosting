#!/bin/bash
# contact_sheet.sh video.mp4 out.jpg  -> 14 frames spread over the reel, for the final visual check
N=$(ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets -of csv=p=0 "$1")
SEL=$(python3 -c "n=$N;print('+'.join(f'eq(n\\\\,{int(n*(i+0.5)/14)})' for i in range(14)))")
ffmpeg -v error -y -i "$1" -vf "select='$SEL',scale=270:-1,tile=7x2" -frames:v 1 "$2"
