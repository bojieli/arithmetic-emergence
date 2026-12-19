#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 run.py "$@"
shasum -a 256 -c replay.sha256
