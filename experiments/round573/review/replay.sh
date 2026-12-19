set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
for job in bound probe recover;do
    "$py" -B "$job.py" >"$job.txt"
done
