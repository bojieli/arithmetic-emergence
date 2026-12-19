set -eu
for h;do
 mier-connect ssh "$h" -- 'cd /public-tools/r753 && tar cf - *.txt' | tar xf -
done
