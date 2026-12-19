set -eu
for file in frozen.sha256 projection.sha256 projected.sha256 prereg.sha256 diagnostic.sha256;do shasum -a 256 -c "$file" >/dev/null;done
mier-connect ssh cloudml2 'cd /public-tools/r579;tar cf - sealed.json case*.npz spatial_case*.npz log'|tar -C data -xf -
cp data/sealed.json .
../../round417/relational/.venv/bin/python verify.py > verification.txt
