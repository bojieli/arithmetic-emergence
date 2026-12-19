#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
if test -f original.cpp;then
 sed 's/  cover.cpp/  original.cpp/' protocol.sha256 |shasum -a 256 -c -
else
 shasum -a 256 -c protocol.sha256
fi
if test -f followup.sha256; then shasum -a 256 -c followup.sha256;fi
if test "${1:-}" = fresh; then
 if test -f acquire.py; then python3 acquire.py >progress.log;else python3 run.py;fi
fi
if test -f freeze.sha256;then shasum -a 256 -c freeze.sha256;fi
if test "${1:-}" != scores && test -f blind.py;then
 if test -f baseline.py; then python3 baseline.py;fi
 python3 blind.py
 if test -f contrast.py;then python3 contrast.py >contrast.txt;fi
fi
if test -f commit.sha256;then shasum -a 256 -c commit.sha256;fi
python3 score.py >summary.txt
shasum -a 256 -c replay.sha256
