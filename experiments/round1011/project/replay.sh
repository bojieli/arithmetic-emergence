set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
if [ "${FULL:-0}" = 1 ]; then
  "$py" build.py
  sh go.sh
fi
"$py" project.py >project.txt
"$py" audit.py >audit.txt
"$py" ../../round1003/screen/energy.py >energy.txt
"$py" score.py >score.txt
"$py" ../../round1003/screen/score.py >full.txt
"$py" delta.py >delta.txt
