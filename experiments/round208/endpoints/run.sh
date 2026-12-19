set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test";rmdir "$tmp"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off source.cpp -o "$tmp/test"
for d in 5 10 20;do "$tmp/test" "$d" >"s$d.dat";done
