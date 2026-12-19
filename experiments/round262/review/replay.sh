#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 witness.py >witness.json
shasum -a 256 -c replay.sha256
