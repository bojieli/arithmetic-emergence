set -eu
py=../../round408/clocks/.venv/bin/python
if [ "${REBUILD:-0}" = 1 ];then
 sh run.sh
 sh refine.sh
 sh late.sh
 "$py" window.py >window.log
fi
"$py" score.py > results.log
"$py" compare.py > compare.log
"$py" summarize.py > compact.log
