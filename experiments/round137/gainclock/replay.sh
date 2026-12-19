#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 fix.sha256 path.sha256 segments.sha256
python3 reproduce.py >run.log
python3 segments.py >path.log
shasum -a 256 -c replay.sha256
