set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
"$py" -B flow.py >flow.txt
"$py" -B phase.py >phase.txt
"$py" -B original.py >original.txt
