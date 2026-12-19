#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 check.py > results.txt
shasum -a 256 -c output.sha256
