#!/bin/sh
# Generate a fictional silent demo in a new file. Requires FFmpeg with drawtext.
set -eu
ffmpeg -nostdin -n -loglevel error -f lavfi -i color=c=0x191836:s=960x540:r=24:d=8 \
  -vf "drawtext=text='Night Shift':fontcolor=white:fontsize=68:x=(w-tw)/2:y=210:enable='lt(t,4)',drawtext=text='Choose a screening':fontcolor=white:fontsize=44:x=(w-tw)/2:y=150:enable='gte(t,4)',drawbox=x=320:y=260:w=320:h=90:color=0xff694b:t=fill:enable='gte(t,4)',drawtext=text='Reserve a seat':fontcolor=white:fontsize=32:x=(w-tw)/2:y=287:enable='gte(t,4)'" \
  -an -c:v libx264 -pix_fmt yuv420p "${1:-night-shift.mp4}"
