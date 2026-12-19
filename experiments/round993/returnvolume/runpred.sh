set -eu
for s in weak mixed pure;do
 ../../round408/clocks/.venv/bin/python predict.py "$s" .5 .0625 1000 >"$s.log" &
done
wait
cat weak.log mixed.log pure.log
