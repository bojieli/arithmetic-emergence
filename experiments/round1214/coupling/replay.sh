set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python generate.py
clang++ -O3 -std=c++17 -mcpu=native -ffast-math couple.cpp -o couple
python run.py >run.log
python score.py >results.log
python supplement.py >extra.log
python evaluate.py >supplement.log
python audit.py
