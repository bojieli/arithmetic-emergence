#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
python3 -B test_selection.py
python3 -B selection.py > scores.log
shasum -a 256 -c inputs.sha256
cat scores.log
