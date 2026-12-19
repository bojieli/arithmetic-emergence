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
if [ "$1" = primary ];then
 trial in 1 1 0 1.25 1 6000 24000 560 550 0
 trial out -1 1 0 1.25 1 6000 24000 560 550 0
 trial inpi 1 1 1 1.25 1 6000 24000 560 550 0
 trial outpi -1 1 1 1.25 1 6000 24000 560 550 0
 trial ain 1 0 0 1.25 1 6000 24000 560 550 0
 trial aout -1 0 0 1.25 1 6000 24000 560 550 0
 trial b 0 1 0 1.25 1 6000 24000 560 550 0
else
 trial "$@"
fi
