set -eu
pids=""
for k in 0 1 2 3 4;do
 (for q in wm mm;do ../../round408/clocks/.venv/bin/python run.py 1 .125 240 "$q" 80 "$k";done)& pids="$pids $!"
done
for p in $pids;do wait "$p";done
