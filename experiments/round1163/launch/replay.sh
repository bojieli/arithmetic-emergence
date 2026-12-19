set -eu
shasum -a 256 -c freeze.sha256
clang++ -std=c++17 -O3 -ffast-math cycle.cpp -o cycle
python3 run.py >data.log
python3 score.py >score.log
