#!/bin/sh
set -eu
cd "$(dirname "$0")"
(cd frozen; shasum -a 256 -c test.sha256)
shasum -a 256 -c phase.sha256
shasum -a 256 -c data.sha256
python3 analyze.py
python3 phase.py
python3 figure.py
shasum -a 256 -c result.sha256
