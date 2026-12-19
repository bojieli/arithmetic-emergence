#!/bin/sh
set -eu
cd "$(dirname "$0")"
p=../../round408/clocks/.venv/bin/python
shasum -c freeze.sha256
shasum -c holdout.sha256
clang++ -O3 -std=c++17 solve.cpp -o solve
"$p" model.py >log.txt
"$p" joint.py >joint.txt
"$p" second.py >second.log
"$p" verify.py >verify.log
"$p" holdout.py >holdout.log
shasum -c holdout.sha256
shasum -c independent.sha256
shasum -c corrected.sha256
shasum -c transfer.sha256
f=../../round1109/isolation/compact
"$p" independent.py "$f" >independent.log
"$p" corrected.py "$f" >corrected.log
"$p" boundary.py >boundary.log
