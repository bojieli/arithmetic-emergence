#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 joint.sha256 spacing.sha256
python3 run.py >run.log
python3 joint.py >joint.log
python3 spacing.py >spacing.log
shasum -a 256 -c replay.sha256 jointreplay.sha256 spacingreplay.sha256
python3 summary.py >summary.txt
