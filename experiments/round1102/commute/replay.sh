#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 -ffp-contract=off kernel.cpp -o "$tmp/test"
../../round408/clocks/.venv/bin/python -B solve.py "$tmp/test" >scores.log
cat scores.log
../../round408/clocks/.venv/bin/python -B mixed.py "$tmp/test" >mixed.log
cat mixed.log
../../round408/clocks/.venv/bin/python -B audit.py >audit.log
cat audit.log
