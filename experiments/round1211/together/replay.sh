set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python generate.py
clang++ -O3 -std=c++17 -mcpu=native -ffast-math together.cpp -o together
python jobs.py >running.log
python score.py >results.log
python extra.py >extra.log
python evaluate.py >long.log
python during.py >during.log
python whole.py >whole.log
