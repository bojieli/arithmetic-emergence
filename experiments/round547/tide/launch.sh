set -eu
py=../../round408/clocks/.venv/bin/python
"$py" -u predict.py -1 & p0=$!
"$py" -u predict.py 0 >even.txt & p1=$!
"$py" -u predict.py 1 >odd.txt & p2=$!
wait "$p0"
wait "$p1"
wait "$p2"
shasum -a 256 opposite_*.npz >predictions.sha256
