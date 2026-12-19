set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
sh run.sh
sh refine.sh & first=$!
sh extra.sh & second=$!
sh long.sh & third=$!
wait "$first"
wait "$second"
wait "$third"
"$py" checks.py >checks.log
"$py" score.py >results.log
"$py" validate.py >validation.log
"$py" longscore.py >long.log
"$py" draw.py
"$py" beat.py >beat.log
