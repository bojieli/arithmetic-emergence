set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python generate.py
clang++ -std=c++17 -O3 -ffast-math -mcpu=native memory.cpp -o memory
python run.py >running.log
python score.py >results.log
