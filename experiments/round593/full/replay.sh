set -eu
c++ -O3 -ffast-math -std=c++17 tangent.cpp -o tangent
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
for file in run longrun control refine;do "$py" "$file.py";done
"$py" verify.py > verify.txt
"$py" local.py > local.txt
"$py" score.py > results.txt
