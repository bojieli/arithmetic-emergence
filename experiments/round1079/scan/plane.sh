set -eu
exe=$(mktemp /tmp/r1079-plane.XXXXXX)
trap 'rm -f "$exe"' EXIT
clang++ -O3 -std=c++17 plane.cpp -o "$exe"
for d in 60 80 100 120 140 160 200;do echo "$d .02";done > plane.jobs
for d in 60 80 120 200;do echo "$d .01";done >> plane.jobs
xargs -P 2 -n 2 "$exe" < plane.jobs |sort -k2n -k4n
