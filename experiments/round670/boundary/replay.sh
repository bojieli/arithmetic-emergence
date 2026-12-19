set -eu
py=../../round408/clocks/.venv/bin/python
"$py" check.py > results.txt
"$py" report_table.py > table.txt
"$py" shell.py > shell.txt
"$py" controls.py > control.txt
