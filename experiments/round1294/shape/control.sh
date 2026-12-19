set -eu
cd "$(dirname "$0")"
clang++ -O3 -std=c++17 ../../round1279/dilate/dilate.cpp -o radial
./radial 1 16 1200 20 .0512 1 1 >ref1.csv
./radial .5 16 1200 20 .0512 1 1 >ref0.5.csv
