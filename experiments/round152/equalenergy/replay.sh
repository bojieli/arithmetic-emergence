#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c prospective.sha256
shasum -a 256 -c data.sha256
python3 prepare.py
python3 design.py
shasum -a 256 -c prospective.sha256
python3 analyze.py
python3 paired.py
shasum -a 256 -c result.sha256
