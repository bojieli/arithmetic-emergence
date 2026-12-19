#!/bin/sh
set -eu
cd "$(dirname "$0")"
if command -v sha256sum >/dev/null;then sha256sum -c SHA256SUMS;else shasum -a 256 -c SHA256SUMS;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.bin *.log *.json "$tmp"/
cd "$tmp"
if test "${FULL:-0}" = 1;then
  python3 forecast.py
  python3 continuum.py
fi
python3 score.py
python3 compare.py
python3 summary.py
