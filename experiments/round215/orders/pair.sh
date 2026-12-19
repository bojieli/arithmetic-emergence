set -eu
cd "$(dirname "$0")"
src=$PWD
shasum -a 256 -c pair.sha256
for i in 2-1 3-1 4-1 6-1 6-2 12-1 12-2 7-1 14-7 9-3 9-2;do
 m=${i%-*};q=${i#*-}
 f=acquire; s=$((340*m+q))
 case $m in 7|14) f=fresh14;s=$((667*m+q));;9) f=fresh18;s=$((667*m+q));;esac
 (sed '/^int main/,$d' "$f.cpp";cat pair.inc) >"$1/probe.cpp"
 c++ -I. -std=c++17 -O3 -DMOD=$m "$1/probe.cpp" -o "$1/probe"
 (cd "$1/$i";echo "$i";python3 "$src/pair.py" ../probe "$s" "$q")
done >pair.txt
