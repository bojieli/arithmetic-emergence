set -eu
py=../../round408/clocks/.venv/bin/python
clang++ -dynamiclib -std=c++17 -O3 -march=native -ffast-math solver.cpp -o solver.dylib
"$py" run.py >data.txt
"$py" cross.py >cross.txt
"$py" panel.py >first.txt
"$py" larger.py >larger.txt
cat first.txt larger.txt >panel.txt
"$py" score.py >summary.txt
"$py" dynamic.py >dynamic.txt
"$py" verify.py >verify.txt
