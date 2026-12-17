#!/bin/sh
# Hidden page first, then the same page with the hiding removed.
set -e
python3 build.py && python3 control.py
rm -f results/*.txt results/*.png results/*.json
for s in page control; do
  mkdir -p results/$s
  node browser.js $s.html results/$s
  .venv/bin/python -W ignore readers.py $s.html results/$s
  node readers.js $s.html results/$s
  echo "== $s"; python3 table.py results/$s
done
