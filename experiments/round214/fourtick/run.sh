set -eu
work=$(mktemp -d)
trap 'rm -f "$work/bin";rmdir "$work"' EXIT
clang++ -O3 -std=c++17 test.cpp -o "$work/bin"
"$work/bin" >trials.txt
