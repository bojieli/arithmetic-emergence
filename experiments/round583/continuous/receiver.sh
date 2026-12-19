set -eu
py=../../round408/clocks/.venv/bin/python
if ! test -s base.npz; then "$py" mixed.py -1; fi
for i in 0 3 6 9 12; do
 for j in "$i" "$((i+1))" "$((i+2))"; do "$py" mixed.py "$j" >"recv$j.log" & done
 wait
done
"$py" mixed.py 15 >recv15.log
