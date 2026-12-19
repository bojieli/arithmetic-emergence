set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c continuum.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/solver";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 approx.cpp -o "$folder/solver"
for r in 1 2;do
 "$folder/solver" .1 84 .05 "$r" >"r$r-.1.dat" 2>"r$r-.1.ray"
done
python3 predict.py
