set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" early.py > early.txt
"$py" score.py > results.txt
"$py" flux.py > flux.txt
"$py" validate.py > validation.txt
"$py" cross.py > cross.txt
"$py" offset.py > offset.txt
"$py" budget.py > budget.txt
