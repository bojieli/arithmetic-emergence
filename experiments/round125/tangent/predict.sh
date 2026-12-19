set -eu
d=$(mktemp -d)
trap 'rm -f "$d/tangent";rmdir "$d"' EXIT
clang++ -O3 -std=c++17 -fno-math-errno tangent.cpp -o "$d/tangent"
python3 predict.py "$d/tangent"
