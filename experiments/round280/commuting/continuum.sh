set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c continuum.sha256
d=$(mktemp -d)
trap 'rm -f "$d/solver";rmdir "$d"' EXIT
for r in 1 2;do
 clang++ -O3 -ffp-contract=off -std=c++17 "mesh$r.cpp" -o "$d/solver"
 "$d/solver" .1 84 .05 "$r" >"r$r-.1.dat" 2>"r$r-.1.ray"
done
python3 predict.py
