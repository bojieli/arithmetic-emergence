set -eu
for k in protocol forecast forecast-code code;do shasum -a 256 -c "$k.sha256";done
d=$(mktemp -d)
trap 'rm -f "$d/r";rmdir "$d"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 response.cpp -o "$d/r"
args=$(python3 -c 'import json;s=json.load(open("forecast.json"));print(s["time"],*s["classes"])')
"$d/r" $args >response.dat
