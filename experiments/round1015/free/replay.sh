set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
if [ "${FULL:-0}" = 1 ];then sh go.sh;fi
(cd ../../round1014/location && "$py" match.py) > match.txt
"$py" audit.py >audit.txt
"$py" score.py >scores.txt
if [ "${FULL:-0}" = 1 ];then
    "$py" birth.py > chi.txt 2> chi.log
    "$py" even.py >even_replay.txt
fi
"$py" born.py --compare >comparison.txt
"$py" windows.py >windows.txt
"$py" extrap.py >extrap.txt
