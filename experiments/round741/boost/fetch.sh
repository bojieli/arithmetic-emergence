set -eu
for h in cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r741b; find . -name "*.dat" -size 1944000c|tar cf - -T -'|tar xf -)&
done
wait
