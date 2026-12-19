#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 lens.sha256
python3 run.py
python3 rays.py
python3 lens.py
shasum -a 256 -c outputs.sha256
