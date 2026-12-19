set -eu
d=$(mktemp -d)
trap 'rm -f "$d/retarded";rmdir "$d"' EXIT
clang++ -O3 -std=c++17 -fno-math-errno retarded.cpp -o "$d/retarded"
python3 retarded.py "$d/retarded"
