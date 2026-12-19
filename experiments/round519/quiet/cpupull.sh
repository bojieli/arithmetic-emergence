set -e
mier-connect ssh cloudml 'cd /public-tools/r519;tar -cf - p_*.npz cpu.log'|tar -xf -
../../round408/clocks/.venv/bin/python fixenergy.py
../../round408/clocks/.venv/bin/python predscore.py >forecast.txt
