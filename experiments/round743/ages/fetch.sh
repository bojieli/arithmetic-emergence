set -eu
for h in cloudml cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r743; find . -name "*.dat" -size 1944000c|tar cf - -T -'|tar xf -)&
done
wait
