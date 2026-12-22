#!/bin/bash
# TikTok cannot take a cover image: its cover is a frame of the video. So the TikTok copy starts with our cover for 0.5 s,
# and on TikTok the cover frame is the first one (Metricool/TikTok "cover" at 0 s).
# Usage: tiktok_copy.sh reel.mp4 cover.jpg out.mp4
set -e
IN="$1"; COVER="$2"; OUT="$3"
ffmpeg -y -loglevel error -i "$IN" -loop 1 -t 0.5 -framerate 30 -i "$COVER" -f lavfi -t 0.5 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[c];[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v];[0:a]aresample=44100,aformat=channel_layouts=stereo[a];[c][2:a][v][a]concat=n=2:v=1:a=1[ov][oa]" \
  -map "[ov]" -map "[oa]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart "$OUT"
