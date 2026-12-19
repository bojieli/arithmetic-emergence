set -eu
d=$(mktemp -d)
trap 'rm -f "$d/m";rmdir "$d"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 model.cpp -o "$d/m"
tags=$(python3 -c 'from choose import tags;print(*tags)')
"$d/m" 32 $tags >micro.part
mv micro.part micro.bin
