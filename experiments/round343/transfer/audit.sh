set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -std=c++17 -O3 audit.cpp -o "$tmp/audit"
"$tmp/audit" < inputs.txt > audit.txt
