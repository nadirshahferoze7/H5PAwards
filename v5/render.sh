#!/usr/bin/env bash
set -eu -o pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -fopenmp v5/perform.cpp -o "$tmp/perform"
ffmpeg -loglevel error -i dist/2.jpg -vf 'scale=3048:2024:flags=lanczos' -f rawvideo -pix_fmt rgb24 "$tmp/art.rgb"
"$tmp/perform" "$tmp/art.rgb" 0 135 | ffmpeg -nostdin -v error -y -f rawvideo -pixel_format rgb24 -video_size 900x900 -framerate 30 -i pipe:0 -i dist/visit-v3-2.mp3 \
 -af 'adelay=300:all=1,apad' -t 4.5 -c:v libx264 -preset veryfast -threads 3 -crf 16 -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 128k -movflags +faststart dist/nursing-station.mp4
ffmpeg -v error -y -i dist/nursing-station.mp4 -frames:v 1 -q:v 2 dist/nursing-poster.jpg
