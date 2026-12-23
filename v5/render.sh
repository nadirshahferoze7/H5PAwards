#!/usr/bin/env bash
set -eu -o pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -fopenmp v5/perform.cpp -o "$tmp/perform"
ffmpeg -loglevel error -i dist/2.jpg -vf 'scale=3048:2024:flags=lanczos' -f rawvideo -pix_fmt rgb24 "$tmp/art.rgb"
# The renderer only draws the transparent foreground. Decode the room once.
"$tmp/perform" "$tmp/art.rgb" 0 135 | ffmpeg -nostdin -v error -y -f rawvideo -pixel_format rgba -video_size 900x900 -framerate 30 -i pipe:0 -c:v ffv1 -threads 3 -pix_fmt bgra "$tmp/nurse.mkv"
ffmpeg -nostdin -v error -y -i v5/station.png -vf scale=900:900:flags=lanczos -frames:v 1 "$tmp/room.png"
ffmpeg -nostdin -v error -y -framerate 30 -loop 1 -i "$tmp/room.png" -i "$tmp/nurse.mkv" -i dist/visit-v3-2.mp3 \
 -filter_complex '[0:v][1:v]overlay=format=rgb:alpha=straight:shortest=1[clip]' -map '[clip]' -map 2:a \
 -af 'adelay=300:all=1,apad' -t 4.5 -c:v libx264 -preset medium -threads 4 -crf 14 -g 150 -sc_threshold 0 -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 128k -movflags +faststart "$tmp/render.mp4"
ffmpeg -v error -y -i "$tmp/render.mp4" -frames:v 1 -q:v 2 "$tmp/poster.jpg"
if [[ -n "${LAYERS_DIR:-}" ]]; then
 mkdir -p "$LAYERS_DIR"
 cp "$tmp/nurse.mkv" "$tmp/room.png" "$LAYERS_DIR/"
fi
if [[ "${EXPORT_ONLY:-0}" == 1 ]]; then exit 0; fi
mv "$tmp/render.mp4" dist/nursing-station.mp4
mv "$tmp/poster.jpg" dist/nursing-poster.jpg
# Reusable foreground with transparency and synchronized sound.
ffmpeg -nostdin -v error -y -i "$tmp/nurse.mkv" -i dist/nursing-station.mp4 -map 0:v -map 1:a \
 -c:v libvpx-vp9 -b:v 0 -crf 18 -pix_fmt yuva420p -auto-alt-ref 0 -deadline good -cpu-used 4 -row-mt 1 -threads 4 \
 -c:a libopus -b:a 96k -t 4.5 "$tmp/nurse.webm"
mv "$tmp/nurse.webm" v5/nurse.webm
