set -eu
for h in cloudml2 cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r759;find . -name "*_440_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
