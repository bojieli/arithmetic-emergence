set -eu
cd "$(dirname "$0")"
clang++ -O3 -std=c++17 evolve.cpp -o evolve
../../round408/clocks/.venv/bin/python run.py > progress.log
../../round408/clocks/.venv/bin/python summary.py > results.txt
for name in flat isotropic backward; do
    ../../round408/clocks/.venv/bin/python run.py "$name" > "${name}_progress.log"
    ../../round408/clocks/.venv/bin/python summary.py "${name}_scores.csv" > "${name}_results.txt"
done
../../round408/clocks/.venv/bin/python table.py > table.txt
../../round408/clocks/.venv/bin/python run.py linear >linear_progress.log
../../round408/clocks/.venv/bin/python harmonic.py >harmonic.txt
