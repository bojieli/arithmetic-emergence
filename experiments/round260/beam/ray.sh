set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c optical.sha256
d=$(mktemp -d)
trap 'rm -f "$d/r";rmdir "$d"' EXIT
clang++ -ffp-contract=off -O3 -std=c++17 ray.cpp -o "$d/r"
for h in .2 .1 .05;do "$d/r" "$h";done >optical.txt
cat optical.txt
