set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test.cpp" "$tmp/a"; rmdir "$tmp"' EXIT
python3 check.py "$tmp/test.cpp"
c++ -std=c++17 -O3 "$tmp/test.cpp" -o "$tmp/a"
"$tmp/a" > full.txt
python3 direct.py > check.txt
python3 experiment.py > scores.txt
cat scores.txt
