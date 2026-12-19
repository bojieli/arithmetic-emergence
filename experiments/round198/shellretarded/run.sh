set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
d=$(mktemp -d)
trap 'rm -f "$d/test";rmdir "$d"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 shell.cpp -o "$d/test"
for k in .4 .2 .1;do date -u;"$d/test" "$k" 84 .05 >"d$k.dat";done
