#!/bin/sh
set -eu
cd "$(dirname "$0")"
../../round408/clocks/.venv/bin/python compare.py >diagnostics.txt
cat diagnostics.txt
