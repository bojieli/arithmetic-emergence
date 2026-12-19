set -eu
(cd ../local;shasum -a 256 -c method.sha256 forecast.sha256 >/dev/null)
shasum -a 256 -c prereg.sha256 secondary.sha256 frozen.sha256 >/dev/null
shasum -a 256 ../local/method.sha256 ../local/forecast.sha256 ../local/prediction.txt >projection.sha256
mier-connect ssh cloudml4 'cd /public-tools/r604;tar cf - sealed.json case*.npz spatial_case*.npz zero*.npz flat*.npz log'|tar -C data -xf -
cp data/sealed.json .
echo "$(cat commitment.txt)  sealed.json"|shasum -a 256 -c -
../../round417/relational/.venv/bin/python verify.py >verification.txt
../../round417/relational/.venv/bin/python position.py >verifiedpositions.txt
