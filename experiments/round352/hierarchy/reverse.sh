#!/bin/sh
set -eu
cd "$(dirname "$0")"
exe=$(mktemp)
trap 'rm -f "$exe"' EXIT
python3 -B broad.py
sed 's/set_shell(true,-/set_shell(true,/g' broad.cpp >reverse.cpp
c++ -O3 -std=c++17 reverse.cpp -o "$exe"
trial(){
 name=$1;shift
 echo "$name"
 "$exe" -1 "$@" 24000 3200 550 0 > "$name.raw"
 gzip -nf "$name.raw"
}
for grid in std refined larger;do
 case "$grid" in
 std) set -- 1.25 1 6000 ;;
 refined) set -- .8 .625 6000 ;;
 larger) set -- 1.25 1 12000 ;;
 esac
 trial "${grid}2p0" 1 0 "$@"
 trial "${grid}2a" 0 0 "$@"
 if [ "$grid" = std ];then
  for a in .5 1 1.5;do trial "${grid}2p${a}" 1 "$a" "$@";done
 fi
done
