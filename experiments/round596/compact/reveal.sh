set -eu
(cd ../time;shasum -a 256 -c method.sha256 alias.sha256 forecast.sha256 >/dev/null)
shasum -a 256 -c prereg.sha256 secondary.sha256 frozen.sha256 fraction.sha256 fractionforecast.sha256 >/dev/null
shasum -a 256 ../time/method.sha256 ../time/forecast.sha256 ../time/prediction.txt > projection.sha256
mier-connect ssh cloudml2 'cd /public-tools/r596;tar cf - clock.json sealed.json case*.npz spatial_case*.npz zero*.npz flat*.npz log'|tar -C data -xf -
cp data/sealed.json data/clock.json .
echo "$(cat commitment.txt)  sealed.json"|shasum -a 256 -c -
../../round417/relational/.venv/bin/python clockscore.py >verification.txt
../../round417/relational/.venv/bin/python position.py >verifiedpositions.txt
cat verification.txt verifiedpositions.txt
