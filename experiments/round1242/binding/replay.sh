set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c current.sha256
clang++ -O3 -std=c++17 -ffast-math -mcpu=native radial.cpp -o radial
python -B run.py >scan.csv
python -B ground.py
python -B long.py
python -B summary.py >summary.csv
shasum -a 256 -c branch.sha256
python -B branch.py
python -B branchscore.py >branches.csv
shasum -a 256 -c checks.sha256
