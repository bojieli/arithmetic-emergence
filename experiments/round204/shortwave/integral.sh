set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c integral.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/s";rmdir "$tmp"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 sum.cpp -o "$tmp/s"
for step in .2 .1 .05 .025;do
 date -u;echo "$step"
 "$tmp/s" "$step" 16 .05 >"s$step.dat"
done
"$tmp/s" .025 24 .05 >scheck.dat
