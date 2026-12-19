set -eu
shasum -a 256 -c protocol.sha256
d=$(mktemp -d)
trap 'rm -f "$d/sim"; rmdir "$d"' EXIT
c++ -O3 -ffp-contract=off -std=c++17 simulate.cc -o "$d/sim"
"$d/sim" > waves.txt
