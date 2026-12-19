set -eu
g++ -std=c++17 -O3 -ffast-math -march=native -pthread packet.cpp -o packet

./packet .05 .025 .001 4 >coarse.bin
./packet .025 .0125 .001 4 >mid.bin
./packet .025 .00625 .001 4 >half.bin
./packet .025 .0125 .01 4 >large.bin
./packet .025 .0125 .001 5 >wide.bin
./packet .0125 .00625 .001 4 >fine.bin
