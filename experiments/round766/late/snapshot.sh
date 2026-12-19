set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r766;find . -name "*_720_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
