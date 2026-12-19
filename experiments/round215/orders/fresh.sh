set -eu
cd "$(dirname "$0")"
src=$PWD
python3 fresh.py
for spec in '14 7 1' '14 14 7' '18 9 3' '18 9 2';do
 d=$1
 (set -- $spec
 name=$2-$3
 c++ -O3 -DMOD=$2 -std=c++17 "fresh$1.cpp" -o "$d/new"
 cd "$d"; mkdir "$name"; cd "$name"
 ../new "$((667*$2+$3))" "$3" 0
 ../extract >edges.txt
 echo "$name"
 shasum -a 256 inputs.bin edges.txt key.txt
 python3 "$src/repair.py"; python3 "$src/score.py" "$2" "$3")
done >fresh.txt
