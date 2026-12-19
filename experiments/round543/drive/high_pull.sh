set -eu
mier-connect ssh cloudml 'cd /public-tools/r543; tar -cf - winner_*_0.032_*.npz reach?.log'|tar -xf -
../../round408/clocks/.venv/bin/python high.py >reach.txt
cat reach.txt
