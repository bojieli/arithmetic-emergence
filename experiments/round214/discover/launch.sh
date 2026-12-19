set -eu
cd "$(dirname "$0")"
python3 build.py
for m in 5 1;do c++ -DMOD=$m -std=c++17 -O3 acquire.cpp -o "$1/acq$m";done
cd "$1"
for a in '5 131 1 0' '5 902 2 1' '5 571 3 0' '1 311 0 0' '5 555 0 1' '5 159 1 1' '5 297 2 0';do
 set -- $a
 mkdir "$2"
 (cd "$2"; ../acq"$1" "$2" "$3" "$4"; shasum -a 256 inputs.bin key.txt >record.sha256)
done
