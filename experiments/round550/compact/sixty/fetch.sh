set -eu
mier-connect ssh cloudml2 'cd /public-tools/r550/sixty;test "$(wc -l <log)" -eq 10 && tar cf - b_*.npz log'|tar -C data -xf -
../../../round417/relational/.venv/bin/python score60.py > summary.txt
