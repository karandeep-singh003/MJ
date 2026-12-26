#!/bin/zsh
# Renders every town layer that does not exist yet, one per Blender run, with retries (the GPU is shared with other work).
cd "$(dirname "$0")/.."; fail=0
for m in day night; do for f in wide tall; do for l in far sign mid near; do
  t=$m; [ $f = tall ] && t=$m-tall; o=studio/render/roof-$t-$l.png; [ -f $o ] && continue
  for n in 1 2 3 4; do LINES_MAX=2 studio/run.sh roof.py $m $f $l; [ -f $o ] && break; sleep 4; done
  [ -f $o ] || { echo "MISSING $o"; fail=1; }
done; done; done; echo "have $(ls studio/render/*.png | wc -l) of 16"; exit $fail
