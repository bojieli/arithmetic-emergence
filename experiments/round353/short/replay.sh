set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
if test "${FULL:-0}" = 1;then
 d=$(mktemp -d)
 trap 'rm -rf "$d"' EXIT
 cp *.py *.cpp "$d/"
 cd "$d"
 for i in micro literal;do
  c++ -std=c++17 -O3 -ffp-contract=off "$i.cpp" -o "$i"
  if test "$i" = micro;then file=raw;else file=literal;fi
  "./$i" >"$file.bin"
 done
fi
for i in proof finite single score singlecheck;do python3 -B "$i.py";done
