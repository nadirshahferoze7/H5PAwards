#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
# Insert the director's goal between complete sentences in Ava's welcome.
ffmpeg -v error -y -i dist/visit-v3-0.mp3 -i dist/visit-v3-7.mp3 -filter_complex \
 '[0:a]asplit[a][b];[a]atrim=end=2.23,asetpts=PTS-STARTPTS[w];[1:a]atrim=start=2.10:end=5.78,asetpts=PTS-STARTPTS[g];[b]atrim=start=2.23,asetpts=PTS-STARTPTS[r];[w][g][r]concat=n=3:v=0:a=1' -b:a 96k dist/briefing.mp3
