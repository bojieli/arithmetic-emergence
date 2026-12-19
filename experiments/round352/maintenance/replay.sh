#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 extension.sha256 source.sha256
if [ "${1:-all}" != scores ]; then
    python3 run.py > jobs.log
fi
shasum -a 256 -c archive.sha256
python3 score.py > summary.log
shasum -a 256 -c output.sha256
cat summary.log
