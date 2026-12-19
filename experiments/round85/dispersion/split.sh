set -eu
d=$(mktemp -d)
trap 'rm -f "$d/again"; rmdir "$d"' EXIT
c++ -O3 -ffp-contract=off -std=c++17 split.cc -o "$d/again"
"$d/again" > split.txt
