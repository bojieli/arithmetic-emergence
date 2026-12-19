set -eu
clang++ -O3 -ffast-math -std=c++17 ../../round1121/plateau/plateau.cpp -o f
clang++ -O3 -ffast-math -std=c++17 ../../round1127/similarity/rescale.cpp -o m
python3 run.py >run.log
