set -eu
src=../../round654/formation/gaussian_1e-05.bin
sed 's/i\*h<260/i*h<780/;s/f=exp(-pow(r\/150,8))/f=exp(-pow(max(0.,(r-600)\/90),8))/' angular.cpp >wide.cpp
clang++ -mcpu=native -std=c++17 -ffast-math -O3 wide.cpp -o wide
./wide 2 .2 70000 30000 1 0 <"$src" >l1_h2_dt.2_free0_wide.txt
./angular 2 .1 70000 30000 1 0 <"$src" >l1_h2_dt.1_free0.txt
