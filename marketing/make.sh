#!/bin/bash
# ./make.sh 01  -> video/hari-01-*.mp4
set -e; cd "$(dirname "$0")"; d=$1
TMP=/tmp/claude-0/s/990625333560/scratchpad/render/$d; rm -rf $TMP; mkdir -p $TMP video
read DUR CUTS TITLE < <(python3 -I -c "import json,sys;m=json.load(open('html/meta.json'))[str(int(sys.argv[1]))];print(m['duration'],' '.join(map(str,m['cuts'])).replace(' ',','),m['title'].lower().replace(' ','-').replace('#',''))" $d)
node render.js day$d $TMP 30
python3 -I sfx.py $TMP/a.wav $DUR ${CUTS//,/ }
ffmpeg -loglevel error -y -framerate 30 -i $TMP/f%04d.png -i $TMP/a.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -movflags +faststart \
  -af "loudnorm=I=-10:TP=-1:LRA=7" -c:a aac -b:a 192k -ar 44100 -shortest "video/hari-$d-$TITLE.mp4" && python3 -I rename.py
rm -rf $TMP; echo "done $d"
