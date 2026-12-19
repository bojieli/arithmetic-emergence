set -eu
cd "$(dirname "$0")"
clang++ -std=c++17 -O3 -Wno-return-type mono.cpp -o mono
clang++ -std=c++17 -O3 -Wno-return-type ../../round976/stationary/wave.cpp -o wave
../../round408/clocks/.venv/bin/python -u rank.py "$@"
../../round408/clocks/.venv/bin/python onset.py
