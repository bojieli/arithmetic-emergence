set -eu
mier-connect ssh cloudml 'cd /public-tools/r519/fine;tar -cf - g_525d180_*.npz fourth.log'|tar -xf - -C fine
../../round408/clocks/.venv/bin/python fourth_score.py|tee fourth_forecast.txt
