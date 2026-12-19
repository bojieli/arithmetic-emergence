set -eu
clang++ -std=c++17 -O3 -ffast-math cycle.cpp -o cycle
python3 run.py >data.log
python3 score.py >score.log
