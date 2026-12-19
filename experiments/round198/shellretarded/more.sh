set -eu
shasum -a 256 -c additional.sha256
d=$(mktemp -d)
trap 'rm -f "$d/test";rmdir "$d"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 more.cpp -o "$d/test"
"$d/test" .1 84 .05 >dextra.dat
