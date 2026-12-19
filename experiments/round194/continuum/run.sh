set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
d=$(mktemp -d)
trap 'rm -f "$d/test";rmdir "$d"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off solve.cpp -o "$d/test"
for r in 10 20 40;do
 for w in 3 2 4;do
  date -u;echo "$r $w"
  "$d/test" "$r" "$w" >"s$r-$w.dat" 2>"s$r-$w.log"
 done
done
