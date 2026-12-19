set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test";rmdir "$tmp"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 ray.cpp -o "$tmp/test"
"$tmp/test" .025 32 .05 >coarse.dat
"$tmp/test" .0125 40 .05 >fine.dat
