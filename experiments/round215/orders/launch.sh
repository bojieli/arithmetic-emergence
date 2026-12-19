set -eu
cd "$(dirname "$0")"
python3 build.py
c++ -O3 -std=c++17 extract.cpp -o "$1/extract"
for m in 3 4 6 12 2;do
 c++ -O3 -DMOD=$m -std=c++17 acquire.cpp -o "$1/acq$m"
 for q in 1 2;do
  if [ $q = 2 ] && [ $m -lt 6 ];then continue;fi
  name=$m-$q
  (cd "$1"; mkdir "$name"; cd "$name"; ../acq$m "$((340*m+q))" "$q" 0; ../extract >edges.txt; shasum -a 256 inputs.bin edges.txt key.txt >record.sha256)
 done
done
