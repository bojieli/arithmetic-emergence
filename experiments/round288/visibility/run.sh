set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c design.sha256
shasum -a 256 -c code.sha256
d=$(mktemp -d)
trap 'rm -f "$d/test";rmdir "$d"' EXIT
clang++ -ffp-contract=off -O3 -std=c++17 test.cpp -o "$d/test"
"$d/test" >results.dat
