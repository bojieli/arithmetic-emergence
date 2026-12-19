set -eu
mkdir -p cold
g++ -std=c++17 -O3 -march=native cold.cpp -o condensate
for mesh in "2 0.2 512" "1 0.2 256" "2 0.2 256"; do
 for p in 128 256 512; do
 test "$mesh" = "2 0.2 512" || test "$p" -eq 256 || continue
 for seed in $(seq 1 8); do
 for rev in 0 1; do for pin in 0 1 2; do
 echo "$seed $rev $pin $mesh $p"
 done; done; done; done
done |xargs -P 6 -n7 bash -c './condensate "$@" >cold/$1_$2_$3_$4_$5_$6_$7.txt' _
