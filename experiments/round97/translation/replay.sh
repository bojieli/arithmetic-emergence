#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c supplement.sha256
shasum -a 256 -c data.sha256
python3 analyze.py
python3 figure.py
shasum -a 256 -c result.sha256
