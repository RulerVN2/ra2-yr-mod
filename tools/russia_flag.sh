#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
convert tools/flags_src/russia.webp -crop 720x352+65+3 +repage -filter Lanczos -resize 43x21! -channel G -gamma 1.65 +channel -colors 128 -type Palette -depth 8 assets/factions/russvi.pcx
convert tools/flags_src/russia.webp -crop 552x322+77+0 +repage -filter Lanczos -resize 24x14! -channel G -gamma 1.5 +channel -bordercolor '#08090c' -border 1 -depth 8 PNG24:launcher/Resources/Russiaicon.png
