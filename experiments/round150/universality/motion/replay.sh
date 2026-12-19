set -eu
for f in protocol code prediction forecast gauss delay raw;do shasum -a 256 -c "$f.sha256";done
sh calibrate.sh
python3 forecast.py
python3 gauss.py
python3 retarded.py
python3 score.py
python3 evaluate.py
python3 compare.py
python3 chart.py
shasum -a 256 -c replay.sha256
