#!/bin/sh
set -eu
cd "$(dirname "$0")"
if command -v sha256sum >/dev/null; then
 sha256sum -c protocol.sha256 source.sha256
else
 shasum -a 256 -c protocol.sha256 source.sha256
fi
python3 -B check.py > summary.txt
python3 -B moments.py > moments.txt
cat summary.txt moments.txt
