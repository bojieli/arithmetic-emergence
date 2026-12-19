set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for f in frozen scorer aperture contrast; do shasum -a 256 -c "$f.sha256"; done
"$py" score.py >results.log
"$py" aperture.py >ratio.log
"$py" contrast.py wide second original free >contrast.log
"$py" scalar.py >replay.log
"$py" signaltest.py >signaltest.log
