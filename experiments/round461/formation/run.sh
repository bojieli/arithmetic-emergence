set -eu
mkdir -p data
g++ -std=c++17 -O3 -march=native sheet.cpp -o sheet
for mesh in "2 0.4 256" "2 0.2 256" "1 0.2 256" "1 0.1 256" "2 0.2 512"; do
 for seed in $(seq 1 8); do
 for rev in 0 1; do for pin in 0 1 2; do
 echo "$seed $rev $pin $mesh"
 done; done; done
done |xargs -P 6 -n6 bash -c './sheet "$@" >data/$1_$2_$3_$4_$5_$6.txt' _
