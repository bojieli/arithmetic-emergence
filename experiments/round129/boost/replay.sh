#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp axis.cpp triax.cpp run.py offaxis.py legacy.json "$tmp/"
python3 "$tmp/run.py"
python3 "$tmp/offaxis.py"
for f in results.json offaxis.json
do
  cmp "$tmp/$f" "$f"
done
echo 'Both JSON files reproduced.'
