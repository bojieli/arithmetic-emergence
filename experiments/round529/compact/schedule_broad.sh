set -eu
while [ ! -f b_220_-2_rad_2_0.05_1100.npz ];do sleep 4;done
sh launch_broad.sh
