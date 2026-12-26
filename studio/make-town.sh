#!/bin/zsh
# npm run town : build the town in Blender, bake day and night light, pack it for the page. Stops at the first step that fails.
cd "$(dirname "$0")"; echo "uv vday vnight day night" > town/bake.txt
for s in town.py town_bake.py town_out.py; do WAIT=1500 ./send.sh $s; tail -n 1 queue/log.txt | grep -q '^END' || { echo "stopped at $s"; exit 1; }; done; node ../tools/build-town3d.mjs
