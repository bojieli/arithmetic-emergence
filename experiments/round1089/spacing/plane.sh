set -eu
exe=$(mktemp /tmp/arithmetic-plane.XXXXXX)
trap 'rm -f "$exe"' EXIT
clang++ -O3 -std=c++17 plane.cpp -o "$exe"
for h in .04 .02;do for width in 80 120 200;do echo "$width .01 $h";done;done|xargs -P 2 -n3 sh -c 'out=$("$0" "$1" "$2" "$3") && echo "h $3 $out"' "$exe"
