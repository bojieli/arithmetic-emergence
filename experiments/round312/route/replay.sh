#!/bin/sh
set -eu
cd "$(dirname "$0")"
if command -v sha256sum >/dev/null;then sha256sum -c SHA256SUMS;else shasum -a 256 -c SHA256SUMS;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.bin *.log standing120.json "$tmp"/
cd "$tmp"
python3 score.py
python3 check.py
