set -eu
for task in score controls orbit speed; do
  ${PYTHON:-../../round408/clocks/.venv/bin/python} "$task.py" >"$task.txt"
done
