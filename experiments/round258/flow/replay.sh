#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 verify.py >verified.json
cat verified.json
