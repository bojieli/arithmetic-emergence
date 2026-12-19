#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B modify.py
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/two_*; rmdir "$tmp"' EXIT
for src in two_*.cpp;do c++ -std=c++17 -O3 "$src" -o "$tmp/${src%.cpp}";done
trial(){
 src=$1;name=$2;d=$3;present=$4;angle=$5;t=$6;shift 6
 echo "$name"
 "$tmp/two_$src" "$d" "$present" "$angle" "$@" 24000 "$t" 550 0 > "$name.raw"
 gzip -nf "$name.raw"
}
for grid in std refined larger;do
 case "$grid" in
 std) set -- 1.25 1 6000 ;;
 refined) set -- .8 .625 6000 ;;
 larger) set -- 1.25 1 12000 ;;
 esac
 for mode in broad heavy reverse;do
  case "$mode" in
   broad) k=1; prefix=$grid;d=1 ;;
   heavy) k=1; prefix=heavy$grid;d=1 ;;
   reverse) k=2; prefix=$grid;d=-1 ;;
  esac
  trial "$mode" "${prefix}${k}p0" "$d" 1 0 3200 "$@"
  if [ "$mode" != reverse ];then trial "$mode" "${prefix}-1p0" -1 1 0 3200 "$@";fi
 done
done
set -- 1.25 1 6000
for mode in broad heavy reverse;do
 case "$mode" in
   broad) k=1; prefix=std;d=1 ;;
   heavy) k=1; prefix=heavystd;d=1 ;;
   reverse) k=2; prefix=std;d=-1 ;;
 esac
 trial "$mode" "${prefix}${k}a" "$d" 0 0 3200 "$@"
 if [ "$mode" != reverse ];then
  trial "$mode" "${prefix}-1a" -1 0 0 3200 "$@"
  trial "$mode" "${prefix}b" 0 1 0 3200 "$@"
  trial "$mode" "${prefix}1rot" 1 1 .37 3200 "$@"
 fi
done
trial evolve in 1 1 0 560 "$@"
trial evolve out -1 1 0 560 "$@"
trial evolve v1_0p 1 1 0 800 "$@"
trial evolve v-1_0p -1 1 0 800 "$@"
