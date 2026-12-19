set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/solver";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 solver.cpp -o "$folder/solver"
for w in 3 2 4;do
 date -u
 "$folder/solver" 16 160 -1 0 "$w" 1 >"p$w.dat"
done
python3 predict.py
shasum -a 256 p*.dat forecast.json >predictions.sha256
nullvalue=$(python3 -c 'import json;print(json.load(open("forecast.json"))["null"])')
for w in 3 2 4;do
 for law in tanh null base;do
  case "$law" in tanh) k=-1;; null) k=$nullvalue;; base) k=1;; esac
  for s in .0002 -.0002;do
   date -u;echo "$w $law $s"
   "$folder/solver" 16 160 .032 "$s" "$w" "$k" >"$law-$w-$s.dat"
  done
 done
done
