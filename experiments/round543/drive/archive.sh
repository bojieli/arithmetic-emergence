set -eu
mier-connect ssh cloudml 'cd /public-tools/r543; test "$(wc -l <direct.log)" = 8 && tar -cf - selected.txt plain.txt guard.txt ratio.txt *.log raw/*selected*.npz'|tar -xf -
../../round408/clocks/.venv/bin/python forecast.py >forecast.txt
cat forecast.txt
