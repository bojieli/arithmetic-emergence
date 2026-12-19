set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
sh build.sh
"$py" infer.py > results.txt
sh extended.sh
"$py" sample.py > sample.txt
