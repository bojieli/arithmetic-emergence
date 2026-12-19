set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python generate.py
clang++ -std=c++17 -O3 -ffast-math -mcpu=native wave.cpp -o wave
python run.py >running.log
python score.py >results.log
python measured.py >measured.log
python audit.py >audit.log
