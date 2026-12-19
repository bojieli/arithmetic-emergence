set -eu
g++ -O3 -march=native -ffast-math pulse.cpp -o pulse
for rate in 8 16; do
   ./pulse 125 $rate 2400 idx125.bin >n125_$rate.out &
   ./pulse 125 $rate 2400 comp125.bin >c125_$rate.out &
   ./pulse 625 $rate 30000 idx625.bin >n625_$rate.out &
   wait
done
