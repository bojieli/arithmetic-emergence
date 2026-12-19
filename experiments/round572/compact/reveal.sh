set -eu
test -s frozen.sha256
mier-connect ssh cloudml2 'cd /public-tools/r572;tar cf - sealed.json b_*.npz spatial_*.npz log'|tar -C data -xf -
cp data/sealed.json .
../../round417/relational/.venv/bin/python verify.py > verification.txt
