set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r746; find . -name "*.dat" -size 1944000c |tar cf - -T -'|tar xf -)&
done
wait
