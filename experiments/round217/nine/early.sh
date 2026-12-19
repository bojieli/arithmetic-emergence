set -eu
shasum -a 256 -c early.sha256
python3 extended.py
tmp=$(mktemp -d)
trap 'unlink "$tmp/test";rmdir "$tmp"' EXIT
for type in ld dd;do
 c++ -std=c++17 -ffp-contract=off -DMOD=9 -O3 "$type.cpp" -o "$tmp/test"
 "$tmp/test" >"$type.txt"
done
python3 early.py >early.txt
