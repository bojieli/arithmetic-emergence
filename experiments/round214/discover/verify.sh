set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
src=$PWD
d=$1
c++ -std=c++17 -O3 extract.cpp -o "$d/extract"
for i in 131 902 571 311 555 159 297;do
 (cd "$d/$i"; echo "$i"; shasum -a 256 -c record.sha256; ../extract >edges.txt; python3 "$src/infer.py"; python3 "$src/score.py"; shasum -a 256 edges.txt weak.json inference.json; if test -f moves.json;then shasum -a 256 moves.json;fi)
done >summary.txt
