set -eu
shasum -a 256 -c precision.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test";rmdir "$tmp"' EXIT
for code in remainder direct;do
 clang++ -DSUB=8 -O3 -ffp-contract=off -std=c++17 "$code.cpp" -o "$tmp/test"
 for d in 5 10 20;do "$tmp/test" "$d" <"s$d.dat" >"$code$d.dat";done
done
