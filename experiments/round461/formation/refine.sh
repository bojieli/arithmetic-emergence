set -eu
mkdir -p fine
for seed in $(seq 1 8); do
 for rev in 0 1; do for pin in 0 1 2; do echo "$seed $rev $pin 1 0.1 256 256"; done; done; done |xargs -P 6 -n7 bash -c './condensate "$@" >fine/$1_$2_$3_$4_$5_$6_$7.txt' _
