set -eu
py=../../round408/clocks/.venv/bin/python
"$py" prepare.py > balance.log
"$py" theory.py > predictions.txt
"$py" adapt.py
clang++ -std=c++17 -ffast-math -march=native -O3 test.cpp -o test
"$py" run.py >results.txt
"$py" extension.py
clang++ -std=c++17 -ffast-math -march=native -O3 pair.cpp -o pair
"$py" pair.py >pair.txt
"$py" compare.py >compare.txt
