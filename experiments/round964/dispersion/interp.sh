set -eu
pids=''
for pair in mm pm mp pp;do
 PAIR=$pair ../../round408/clocks/.venv/bin/python interp.py .25 .125 240 & pids="$pids $!"
done
for p in $pids;do wait "$p";done
