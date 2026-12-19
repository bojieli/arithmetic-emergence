set -eu
shasum -a 256 -c sign.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/medium";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 corrected.cpp -o "$folder/medium"
for a in .0002 -.0002 0;do date -u;"$folder/medium" 16 160 .032 "$a" >"e16-$a.dat";done
date -u
"$folder/medium" 32 160 -1 0 >"c32.dat"
date -u
