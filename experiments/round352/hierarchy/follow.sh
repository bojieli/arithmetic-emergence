#!/bin/sh
set -eu
cd "$(dirname "$0")"
exe=$(mktemp)
trap 'rm -f "$exe"' EXIT
c++ -O3 -std=c++17 evolve.cpp -o "$exe"
trial(){
 name=$1;shift
 echo "$name"
 "$exe" "$@" > "$name.raw"
 gzip -nf "$name.raw"
}
t=$(cat chosen.txt)
for d in 1 -1; do
 for a in 0 .5 1 1.5;do
  trial "v${d}_${a}p" "$d" 1 "$a" 1.25 1 6000 24000 "$t" 550 0
 done
 trial "omit${d}" "$d" 0 0 1.25 1 6000 24000 "$t" 550 0
done
for d in 1 -1; do
 trial "long${d}" "$d" 1 0 1.25 1 12000 40000 "$t" 550 0
 trial "fine${d}" "$d" 1 0 .8 .625 6000 24000 "$t" 550 0
 trial "primlarge${d}" "$d" 1 0 1.25 1 12000 24000 560 550 0
 trial "primfine${d}" "$d" 1 0 .8 .625 6000 24000 560 550 0
done
