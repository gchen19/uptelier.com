#!/usr/bin/env bash
# Cuts the recordings in Uptelier's docs/demos down to the screens in them, because
# the site draws the phone and the captions itself. Needs ffmpeg with libx264.
#
#   scripts/make_demos.sh ../uptelier            # a checkout of gchen19/uptelier
#
# The numbers are where scripts/demos/record.js puts the screens in its frame. If the
# recordings get another layout, measure them again. When a story changes, change its
# captions and their times in _data/demos.yml too.
set -euo pipefail
src="$1/docs/demos"
out="$(cd "$(dirname "$0")/.." && pwd)/assets/demos"

cut() { # recording, output name, crop, width, second of the still
  ffmpeg -v error -nostdin -y -i "$src/$1.mp4" -vf "crop=$3,scale=$4:-2" -an \
    -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -movflags +faststart "$out/$2.mp4"
  ffmpeg -v error -nostdin -y -ss "$5" -i "$src/$1.mp4" -vf "crop=$3,scale=$4:-2" \
    -frames:v 1 -q:v 4 "$out/$2.jpg"
}
phone=780:1400:892:60
cut part-review       part    "$phone" 640 10.3
cut board-review      board   "$phone" 640 10
cut fpga-timing       fpga    "$phone" 640 10
cut chip-layout       chip    "$phone" 640 9.4
cut question-a-slide  slides  "$phone" 640 26.8
cut before-you-order  order   "$phone" 640 3.6
cut unblock-agent     unblock "$phone" 640 8.4
cut desk-to-phone     desk    1500:1000:88:300 1200 12.6
cut desk-to-phone     sofa    592:1062:1720:256 480 12.6
