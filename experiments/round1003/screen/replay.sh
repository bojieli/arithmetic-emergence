set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
if [ ! -e chi.npy ];then "$py" screen.py 2>screen.log;fi
if [ "${FULL:-0}" = 1 ]; then
    "$py" build.py
    sh go.sh
fi
"$py" energy.py >energy.txt
"$py" estimate.py >estimate.txt
"$py" audit.py >audit.txt
"$py" score.py >score.txt
"$py" paired.py >paired.txt
"$py" odd.py >odd.txt
