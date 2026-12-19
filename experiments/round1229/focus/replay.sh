set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python generate.py
clang++ -O3 -std=c++17 -ffast-math -mcpu=native focus.cpp -o focus
python run.py >running.log
python score.py >results.log
