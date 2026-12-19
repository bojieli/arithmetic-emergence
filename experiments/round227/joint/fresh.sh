set -eu
tmp=$(mktemp -d)
trap 'unlink "$tmp/field"; rmdir "$tmp"' EXIT
sed 's/{4.,-4.,.04,-.04}/{4.,-4.,7.5,-7.5,.04,-.04}/' field.cpp >new.cpp
c++ -O3 -std=c++17 new.cpp -o "$tmp/field"
sed 's/772902/887031/g;s/i%7/i%5/g;s/242/244/g;s/blind.jsonl/fresh.jsonl/g;s/key.json/new-key.json/g' acquisition.py >new.py
python3 new.py "$tmp/field"
