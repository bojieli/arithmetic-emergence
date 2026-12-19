set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 followup.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/u"; rmdir "$tmp"' EXIT
for m in 5 7 9 11 15 21 27; do
 c++ -std=c++17 -O3 -DORDER=$m uniform.cpp -o "$tmp/u"
 "$tmp/u"
done > data.txt
c++ -O3 -std=c++17 full.cpp -o "$tmp/u"
"$tmp/u" > ref.txt
python3 score.py
shasum -a 256 -c collision.sha256
sed 's/for(int q=0;q<m;q++)for(int r=1;r<m;r++)/for(int q=1;q<=1;q++)for(int r:{3,4})/; /if(m>11/d' uniform.cpp | c++ -O3 -std=c++17 -DORDER=12 -x c++ - -o "$tmp/u"
"$tmp/u" > m12.txt
sed 's/for(int m:{5,9,15})for(int r=1;r<m;r++)/for(int m:{12})for(int r:{3,4})/' full.cpp | c++ -O3 -std=c++17 -x c++ - -o "$tmp/u"
"$tmp/u" > real12.txt
python3 collision.py
