#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 generate.py
python3 analyze.py
python3 constants.py
python3 bound.py
shasum -a 256 -c replay.sha256
