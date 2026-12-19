set -eu
(cd ../distance;shasum -a 256 -c method.sha256 forecast.sha256 >/dev/null)
shasum -a 256 -c prereg.sha256 secondary.sha256 frozen.sha256 >/dev/null
shasum -a 256 ../distance/method.sha256 ../distance/forecast.sha256 ../distance/prediction.txt > projection.sha256
mier-connect ssh cloudml2 'cd /public-tools/r590;tar cf - sealed.json case*.npz spatial_case*.npz zero*.npz flat*.npz log'|tar -C data -xf -
cp data/sealed.json .
echo "$(cat commitment.txt)  sealed.json"|shasum -a 256 -c -
../../round417/relational/.venv/bin/python verify.py >verification.txt
../../round417/relational/.venv/bin/python position.py >verifiedpositions.txt
cat verification.txt verifiedpositions.txt
