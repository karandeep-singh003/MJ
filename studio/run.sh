#!/bin/zsh
# Runs one script in a separate background Blender at low priority. Never touches a Blender that is already open.
setopt pipefail
cd "$(dirname "$0")/.." && nice -n 10 /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 --python "studio/$1" -- "${@:2}" 2>&1 | grep -E 'RENDERED|TRIS|TAB|Error|error|Traceback|line [0-9]+|^[A-Z]+ |mm ' | grep -vE 'INFO|Saved' | cut -c1-160 | tail -${LINES_MAX:-25}
