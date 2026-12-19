set -eu
d=$(mktemp -d)
trap 'rm -f "$d/c";rmdir "$d"' EXIT
clang++ -O3 -std=c++17 overlap.cpp -o "$d/c"
python3 calibrate.py "$d/c"
