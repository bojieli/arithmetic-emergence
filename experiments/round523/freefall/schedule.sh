set -eu
while [ ! -f w_d_300_0_uniform_2_0.05_1100.npz ];do sleep 4;done
sh launch_refine.sh
