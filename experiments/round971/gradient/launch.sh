set -eu
pids=""
for q in mixed weak pure;do
 ../../round408/clocks/.venv/bin/python make.py .5 .02 200 $q & pids="$pids $!"
done
for p in $pids;do wait "$p";done
