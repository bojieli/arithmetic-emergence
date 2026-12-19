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
run_trial coarse .4 84 .05
run_trial medium .2 84 .05
run_trial off .4 84 0
run_trial half .2 84 .025
run_trial large .2 104 .05
run_trial fine .1 84 .05
