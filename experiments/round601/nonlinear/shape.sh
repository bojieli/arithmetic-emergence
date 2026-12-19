set -eu
g++ -O3 -march=native -ffast-math drive.cpp -o drive
for rate in 8 16; do
 ./drive 625 $rate 1200 idx625.bin weights$rate.bin >dn_$rate.out &
 ./drive 625 $rate 1200 comp625.bin weights$rate.bin >dc_$rate.out &
done
wait
