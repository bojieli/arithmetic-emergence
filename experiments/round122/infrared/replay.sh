#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 cancel.sha256 rotating.sha256
tmp=$(mktemp -d /tmp/infrared.XXXXXX)
trap 'rm -rf "$tmp"' EXIT
c++ -std=c++17 -O3 green.cpp -o "$tmp/green"
"$tmp/green" > green.txt
python3 full.py
python3 cancel.py
python3 summary.py
python3 uniform.py
python3 rotating.py
shasum -a 256 -c output.sha256
