# ref.sh: render the 5 reference frames, grade them, tile to $1
export FACTORY=/home/claude/reel-hosting/factory
TIMELINE=timeline.json python3 scene.py -- 0.5 $PWD/ref_ 0 299 30,90,150,210,270 > /tmp/claude-0/ref.log 2>&1; grep -E "Error|Traceback|line [0-9]" /tmp/claude-0/ref.log | head
G=$(python3 -c 'import sys;sys.path.insert(0,"/home/claude/reel-hosting/factory/lib");from look import cinema_grade;print(cinema_grade("case"))')
for f in ref_0*.jpg; do ffmpeg -v error -y -i $f -vf "$G" -frames:v 1 g_$f; done
ffmpeg -v error -y -i g_ref_0030.jpg -i g_ref_0090.jpg -i g_ref_0150.jpg -i g_ref_0210.jpg -i g_ref_0270.jpg -filter_complex "hstack=5,scale=2000:-1" $1
