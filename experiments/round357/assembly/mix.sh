#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/solver"; rmdir "$tmp"' EXIT
python3 -B mix.py
trial(){
 name=$1;shift
 "$tmp/solver" "$@" > "$name.raw"
 gzip -nf "$name.raw"
}
for m in broad heavy;do
 c++ -O3 -std=c++17 "mix_$m.cpp" -o "$tmp/solver"
 for rho in .25 .50 .75;do
  for p in 0 .5 1 1.5;do
   trial "mix${m}_${rho}_${p}" 1 1 "$p" 1.25 1 6000 24000 3200 550 0 "$rho"
  done
 done
 c++ -O3 -std=c++17 "direct_$m.cpp" -o "$tmp/solver"
 trial "direct$m" 1 1 .5 1.25 1 6000 24000 3200 550 0
done
