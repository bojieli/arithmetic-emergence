#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
py=../../round408/clocks/.venv/bin/python
clang++ -O3 -std=c++17 -ffp-contract=off opt.cpp -o "$tmp/choose"
clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off ../../round965/audit/certify.cpp -o "$tmp/test"
for group in 0 2; do
for b in 0 1; do
 "$py" gen.py "$group" "$b" >"$tmp/raw"
 "$tmp/choose" <"$tmp/raw" >"$tmp/out$b" 2>"g${group}-cuts$b"
done
cat "$tmp/out0" "$tmp/out1" >"$tmp/words"
"$py" independent.py "$group" "$tmp/words"
shasum -a 256 <"$tmp/words"
"$py" verify.py "$tmp/words" >"$tmp/input"
"$tmp/test" <"$tmp/input" >"cert$group.log"
tail -1 "cert$group.log"
done
