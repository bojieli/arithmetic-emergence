set -eu
/usr/local/cuda/bin/nvcc -O3 -arch=native -std=c++17 angular.cu -o angular
