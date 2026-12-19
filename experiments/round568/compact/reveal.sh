set -eu
test -s frozen.sha256
mier-connect ssh cloudml2 'cd /public-tools/r568;tar cf - sealed.json [bw]_*.npz log'|tar -C data -xf -
cp data/sealed.json .
../../round417/relational/.venv/bin/python verify.py > verification.txt
