#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ]; then
    python3 auditprofile.py > shape.log
    python3 make.py
    python3 run.py > run.log
fi
python3 score.py > score.log
cat score.log
