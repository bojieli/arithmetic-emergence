set -eu
mier-connect ssh cloudml2 'cd /public-tools/r547/transfer;test "$(wc -l <log)" -eq 10 && tar cf - b_*.npz log'|tar -C data -xf -
../../../round417/relational/.venv/bin/python score.py > summary.txt
