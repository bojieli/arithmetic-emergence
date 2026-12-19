#!/bin/sh
set -eu
cd "$(dirname "$0")"
(cd base; shasum -a 256 -c test.sha256)
(cd original; shasum -a 256 -c extended.sha256)
shasum -a 256 -c neutral.sha256
shasum -a 256 -c channels.sha256
shasum -a 256 -c data.sha256
python3 analyze.py
python3 channels.py
python3 figure.py
shasum -a 256 -c result.sha256
