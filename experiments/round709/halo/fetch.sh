set -eu
for h;do
 mier-connect ssh "$h" -- 'cd /public-tools/r709 && tar cf - *.txt *.log *.smoke' | tar xf -
done
