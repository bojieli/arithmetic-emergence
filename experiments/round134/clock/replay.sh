#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp wave.cpp run.py "$tmp/"
python3 "$tmp/run.py"
cmp "$tmp/results.json" results.json
echo 'Launch data reproduced.'
