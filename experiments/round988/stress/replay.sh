set -eu
cd "$(dirname "$0")"
P=../../round408/clocks/.venv/bin/python
if test "${1:-}" = full;then
 sh shell.sh
 sh quarter.sh
 for mesh in '.5 .04' '.5 .02' '.2 .02';do
  sh run.sh $mesh 1600
  sh moment.sh $mesh 1600
 done
fi
"$P" compare.py >check.log
"$P" summary.py >summary.log
"$P" convergence.py >convergence.log
cat summary.log
