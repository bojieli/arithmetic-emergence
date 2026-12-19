set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
P=../../round408/clocks/.venv/bin/python
for name in probe local active; do
 log=$name
 if test "$name" = probe;then log=scores;fi
 "$P" "$name.py" > "$log.repeat"
 diff "$log.log" "$log.repeat"
done
