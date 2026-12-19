set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test";rmdir "$tmp"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 oscillator.cpp -o "$tmp/test"
for d in 5 10 20;do "$tmp/test" "$d" <"s$d.dat" >"o$d.dat";done
