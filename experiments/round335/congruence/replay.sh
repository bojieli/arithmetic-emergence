#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 -B check.py > periodic.txt
python3 -B check.py --twist > twist.txt
shasum -a 256 -c output.sha256
