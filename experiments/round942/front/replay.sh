set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/bound words.txt && rmdir "$tmp"' EXIT
$py prepare.py >prepare.txt
clang++ -O3 -std=c++17 bound.cpp -o "$tmp"/bound
"$tmp"/bound <words.txt >bound.txt
$py sample.py >sample.txt
$py scaled.py >scaled.txt
$py long.py >long.txt
