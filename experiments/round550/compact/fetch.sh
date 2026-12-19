set -eu
test "$(wc -l <projection.sha256)" -eq 10
mier-connect ssh cloudml2 'cd /public-tools/r550;test "$(wc -l <log)" -eq 11 && tar cf - [bw]_*.npz log logangular'|tar -C data -xf -
../../round417/relational/.venv/bin/python score.py > summary.txt
