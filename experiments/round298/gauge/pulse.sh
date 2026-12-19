set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c pulse.sha256
d=$(mktemp -d)
trap 'rm -f "$d/p";rmdir "$d"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 pulse.cpp -o "$d/p"
"$d/p" >pulse.dat
