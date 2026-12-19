set -eu
shasum -a 256 -c protocol.sha256
d=$(mktemp -d)
trap 'rm -f "$d/planes"; rmdir "$d"' EXIT
c++ -std=c++17 -O3 planes.cpp -o "$d/planes"
for i in 0 2 4 6;do
 "$d/planes" "$i" >"$i.log" &
 "$d/planes" "$((i+1))" >"$((i+1)).log" &
 wait
done
