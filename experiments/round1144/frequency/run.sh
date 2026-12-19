set -eu
clang++ -O3 -ffast-math -std=c++17 ../../round1127/similarity/mix.cpp -o mix
python3 launch.py >run.log
