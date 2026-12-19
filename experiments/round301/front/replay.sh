set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 units.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/r"; rmdir "$tmp"' EXIT
c++ -std=c++17 -O3 front.cpp -o "$tmp/r"
python3 ideal.py | awk '{print $1,$2,$3,$4,0,0}' > cases.txt
"$tmp/r" scan < cases.txt > scan.txt
python3 infer.py > inputs.txt
"$tmp/r" < inputs.txt > raw.txt
python3 score.py > summary.txt
cat summary.txt
