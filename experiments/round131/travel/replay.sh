#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 holdout.sha256
python3 run.py >run.log
python3 holdout.py >holdout.log
python3 check.py
python3 analyze.py
shasum -a 256 -c outputs.sha256
