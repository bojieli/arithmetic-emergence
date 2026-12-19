#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c test.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 divergence.py
python3 figure.py
shasum -a 256 -c result.sha256
