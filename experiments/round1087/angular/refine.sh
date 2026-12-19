set -eu
src=../../round654/formation/gaussian_1e-05.bin
./angular 1 .05 40000 30000 2 0 <"$src" >l2_h1_dt.05_free0.txt
