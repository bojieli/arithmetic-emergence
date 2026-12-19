#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 sweep.py
python3 source.py
python3 graph.py
shasum -a 256 -c output.sha256
