set -eu
while [ ! -f ../corrected/w_220_0_uniform_1.5_0.1_1100.npz ]; do sleep 4;done
sh launch.sh
while [ ! -f b_220_0_source_2_0.1_1100.npz ];do sleep 4;done
sh launch_angular.sh
