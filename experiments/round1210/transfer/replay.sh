set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
clang++ -O3 -std=c++17 -ffast-math -mcpu=native transfer.cpp -o transfer
python run.py >progress.log
python score.py >results.log
python smooth.py >smooth.log
python limit.py >limit.log
