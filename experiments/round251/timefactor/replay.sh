#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 certify.py > certified.json
python3 audit.py > audit.json
cat certified.json audit.json
