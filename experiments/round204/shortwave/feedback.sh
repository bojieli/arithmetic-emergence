set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c feedback.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/solver";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 feedback.cpp -o "$folder/solver"
for step in .2 .1;do
 for wave in 0 0.5 1 2 4;do
  date -u;echo "$step $wave"
  "$folder/solver" "$step" 84 .05 "$wave" >"f$step-$wave.dat"
 done
done
