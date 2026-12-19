#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check.py > results.txt
if command -v sha256sum >/dev/null; then
 sha256sum -c manifest.sha256
else
 shasum -a 256 -c manifest.sha256
fi
