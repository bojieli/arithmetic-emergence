set -eu
test -s projection.sha256
test -s frozen.sha256
mier-connect ssh cloudml2 'cd /public-tools/r566/far;test "$(wc -l <log)" -eq 10 && tar cf - sealed.json b_*.npz spatial_b_*.npz log'|tar -C data -xf -
cp data/sealed.json .
../../../round417/relational/.venv/bin/python verify.py > verification.txt
