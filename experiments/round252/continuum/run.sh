set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/solver";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 approx.cpp -o "$folder/solver"
for r in 0;do
 for h in .2 .1;do
  date -u;echo "$h $r"
  "$folder/solver" "$h" 84 .05 "$r" >"r$r-$h.dat" 2>"r$r-$h.ray"
 done
done
python3 predict.py
