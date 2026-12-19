set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r756;find . -name "*_520_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
