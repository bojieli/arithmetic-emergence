#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 acquire.py
python3 run.py >run.log
shasum -a 256 -c outputs.sha256
