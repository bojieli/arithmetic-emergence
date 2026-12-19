set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
if test "${FULL:-0}" = 1;then
 d=$(mktemp -d)
 trap 'rm -rf "$d"' EXIT
 cp *.py *.cpp "$d/"
 cd "$d"
 c++ -std=c++17 -O3 -ffp-contract=off impulse.cpp -o impulse
 ./impulse >raw.txt
fi
for i in theorem bound score;do python3 -B "$i.py";done
