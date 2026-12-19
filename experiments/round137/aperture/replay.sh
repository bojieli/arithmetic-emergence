#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 allsites.sha256 nested.sha256 sources.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 -B rerun.py >acquire.log
 python3 -B hold.py >hold.log
fi
python3 -B aperture.py >run.log
python3 -B score.py >score.log
python3 -B allsites.py >all.log
python3 -B nested.py >nested.log
shasum -a 256 -c replay.sha256
