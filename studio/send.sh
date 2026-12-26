#!/bin/zsh
# Runs one script in MJ's visible Blender window (opens the window if needed) and waits for it.  studio/send.sh kite.py
cd "$(dirname "$0")"; mkdir -p queue; pgrep -f 'MJ/studio/live.py' >/dev/null || { open -na Blender --args --factory-startup --window-maximized --python "$PWD/live.py"; sleep 5; }
: > queue/log.txt; cp "$1" "queue/.$1" && mv "queue/.$1" "queue/$1"; n=0; until grep -qE '^(END|FAILED) ' queue/log.txt || [ $n -gt ${WAIT:-280} ]; do sleep 1; n=$((n+1)); pgrep -f 'MJ/studio/live.py' >/dev/null || { echo 'Blender window closed or crashed'; break; }; done; grep -vE 'INFO|^$' queue/log.txt | cut -c1-200 | tail -${LINES_MAX:-25}
