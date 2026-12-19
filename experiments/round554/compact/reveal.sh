set -eu
test -s frozen.sha256
test -s projection.sha256
mier-connect ssh cloudml2 'cd /public-tools/r554;tar cf - sealed.json [bw]_*.npz log logangular'|tar -C data -xf -
cp data/sealed.json .
../../round417/relational/.venv/bin/python verify.py > verification.txt
../../round417/relational/.venv/bin/python redact.py
