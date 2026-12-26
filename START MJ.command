#!/bin/zsh
# Starts the MJ website on this Mac and opens it in the browser.
cd "$(dirname "$0")"; [ -d node_modules ] || npm install
if curl -s -o /dev/null http://localhost:5200; then open http://localhost:5200; else (sleep 2; open http://localhost:5200) & npm run dev; fi
