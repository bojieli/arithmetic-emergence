#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 build.py
shasum -a 256 -c freeze.sha256
tail -4 inputs.sha256 |shasum -a 256 -c -
