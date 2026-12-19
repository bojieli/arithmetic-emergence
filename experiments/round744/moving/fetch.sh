set -eu
for h;do
 mier-connect ssh "$h" -- 'cd /public-tools/r744 && tar cf - *.txt *_*.log' | tar xf -
done
