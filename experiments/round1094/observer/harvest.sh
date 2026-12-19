set -eu
for host in cloudml2 cloudml3;do
 mier-connect ssh "$host" 'cd /dev/shm/r1094; for f in score?.csv;do test "$(wc -l <"$f")" -eq 289 || exit 1;done; tar cf - score?.csv lane?.log'|tar xf -
done
../../round408/clocks/.venv/bin/python summarize.py |tee results.log
