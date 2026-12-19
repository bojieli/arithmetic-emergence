set -eu
d=$(mktemp -d)
trap 'rm -f "$d/inverse"; rmdir "$d"' EXIT
c++ -std=c++17 -O3 -ffp-contract=off inverse.cc -o "$d/inverse"
for n in 400 550 800 1000 1100; do "$d/inverse" "$n" >"$n.static"; done
