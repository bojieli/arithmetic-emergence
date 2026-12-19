set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python generate.py
clang++ -O3 -ffast-math -std=c++17 -mcpu=native slow.cpp -o slow
python run.py >running.log
python score.py >results.log
python envelope.py >limit.log
