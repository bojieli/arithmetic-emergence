set -eu
for q in weak mixed pure;do
 ../../round408/clocks/.venv/bin/python ../../round983/energy/charge.py "$q" .5 .01 &
done
wait
sh run.sh .5 .01 1600
sh moment.sh .5 .01 1600
