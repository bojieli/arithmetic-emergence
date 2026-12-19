#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c phase.sha256
shasum -a 256 -c data.sha256
grep -v '^slices ' packet1.txt | cmp - ../../round97/translation/packet1.txt
python3 phase.py
shasum -a 256 -c result.sha256
