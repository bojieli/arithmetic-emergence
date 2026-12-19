set -eu
cd /dev/shm/ae1360
sha256sum -c freeze.sha256 >&2
exe=$(mktemp ./terms.XXXXXX)
trap 'rm -f "$exe"' EXIT
base64 -d |g++ -O3 -std=c++17 -x c++ - -o "$exe"
for h in 1 0.5;do for s in $(seq 153 160);do for c in 0 1;do "$exe" 1.25 "$h" .0625 3 1 "$s" "$c";done;done;done
