set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 predict.sha256
python3 build.py
tmp=$(mktemp -d)
trap 'unlink "$tmp/probe"; unlink "$tmp/equal.cpp"; rmdir "$tmp"' EXIT
c++ -std=c++17 -O2 -DWIDTH=10 field.cpp -o "$tmp/probe"
"$tmp/probe" > raw.txt
python3 score.py > summary.txt
cat summary.txt
shasum -a 256 -c sensitivity.sha256
sed 's/+.07\*cos/+.1*cos/' field.cpp >"$tmp/equal.cpp"
c++ -I. -std=c++17 -O2 -DWIDTH=10 "$tmp/equal.cpp" -o "$tmp/probe"
"$tmp/probe" >equal.txt
python3 sensitivity.py >sensitivity.txt
cat sensitivity.txt
