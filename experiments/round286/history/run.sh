set -eu
shasum -a 256 -c late.sha256
d=$(mktemp -d)
trap 'rm -f "$d/late";rmdir "$d"' EXIT
clang++ -ffp-contract=off -O3 -std=c++17 late.cpp -o "$d/late"
"$d/late" >late.dat
