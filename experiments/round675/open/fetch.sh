set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r675 && tar cf - *.txt'|tar xf -)&
done
wait
