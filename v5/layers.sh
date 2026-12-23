#!/usr/bin/env bash
# Rebuild an individual transparent motion pass, with the matching still beneath it.
set -eu -o pipefail
if [[ $# -ne 2 || ! $1 =~ ^([0-9]|[12][0-9]|3[0-3])$ ]]; then
 echo "Usage: bash v5/layers.sh SCENE_0_TO_33 OUTPUT_FOLDER" >&2
 exit 1
fi
id=$1
mkdir -p "$2"
out=$(realpath "$2")
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ $id == 2 ]]; then
 EXPORT_ONLY=1 LAYERS_DIR="$tmp" bash v5/render.sh
 cp "$tmp/room.png" "$out/2.png"
 cp "$tmp/nurse.mkv" "$out/2.mkv"
 exit
fi
python3 - "$id" "$tmp" <<'PY'
import sys
sys.path.insert(0,'v5')
import motion as m
i=int(sys.argv[1])
tmp=m.Path(sys.argv[2])
audio=m.D/('briefing.mp3' if i==0 else 'closing.mp3' if i==33 else f'visit-v3-{i}.mp3')
m.speech(audio).tofile(tmp/'cue')
art=m.D/('celebration.png' if i==33 else str(m.story['s'][i][0])+'.jpg')
if art.name=='2.jpg':
 m.run(*m.ff,'-i',art,'-vf','scale=3048:2024:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24',tmp/'art.rgb')
 m.run(*m.ff,'-i','v5/station.png','-vf','scale=600:600:flags=lanczos','-frames:v',1,tmp/'base.png')
else:
 m.run(*m.ff,'-i',art,'-vf',m.framing(i),'-frames:v',1,'-f','rawvideo','-pix_fmt','bgra',tmp/'bg')
 m.run(*m.ff,'-f','rawvideo','-s','600x600','-pix_fmt','bgra','-i',tmp/'bg','-frames:v',1,tmp/'base.png')
PY
render(){
 if [[ -e "$tmp/art.rgb" ]]; then
  g++ -std=c++17 -O3 -ffast-math -fopenmp -DDIALOGUE v5/perform.cpp -o "$tmp/play"
  "$tmp/play" "$tmp/art.rgb" 0 "$(( $(stat -c %s "$tmp/cue") / 12 ))" "$tmp/cue"
 else
  g++ -std=c++17 -O3 -ffast-math -DTRANSPARENT v5/animate.cpp -l:libcairo.so.2 -o "$tmp/play"
  "$tmp/play" "$id" "$tmp/cue" "$tmp/bg"
 fi
}
render | ffmpeg -v error -y -f rawvideo -pixel_format rgba -video_size 600x600 -framerate 24 -i pipe:0 -c:v ffv1 -pix_fmt bgra -threads 3 "$out/$id.mkv"
cp "$tmp/base.png" "$out/$id.png"
