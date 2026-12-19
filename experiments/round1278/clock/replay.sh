set -eu
cd "$(dirname "$0")"
python3 make.py
shasum -a 256 -c freeze.sha256
clang++ -O3 -std=c++17 clock.cpp -o clock
python3 run.py
python3 score.py >snapshot.txt
