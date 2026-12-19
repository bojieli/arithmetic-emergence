set -eu
ssh cloudml3 'cd /public-tools/r486; tar -cf - *0.5_500.0_4_0.npz *.log test.cpp'|tar -xf -
