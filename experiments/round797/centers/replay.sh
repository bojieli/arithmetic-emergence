set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
"$py" rigid.py >rigid.txt
"$py" compare.py >summary.txt
for sig in 5 6 7; do "$py" moments.py "$sig" >"moments$sig.txt"; done
"$py" matrix.py >matrix.txt
"$py" leakage.py >leakage.txt
"$py" carrier.py >carrier.txt
"$py" transfer.py >transfer.txt
