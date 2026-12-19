set -eu
py=../../round408/clocks/.venv/bin/python
for n in 6 10;do "$py" grid.py "$n" 16 10 >paths$n.txt; done
# use same histories up to 10 sweeps. Keep primary outputs in place.
sed 's/panel{n}/long\/panel{n}/' grid.py >longrun.py
"$py" longrun.py 8 16 100 > long/paths8.txt
rm longrun.py
