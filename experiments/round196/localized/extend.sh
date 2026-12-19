set -eu
shasum -a 256 -c code.sha256
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/app";rmdir "$tmp"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 radial.cpp -o "$tmp/app"
run_trial(){
 echo "$@";date -u
 "$tmp/app" "$2" "$3" "$4" >"$1.dat"
}
run_trial finer .05 84 .05
