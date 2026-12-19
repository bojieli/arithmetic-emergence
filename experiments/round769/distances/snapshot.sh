set -eu
for h in cloudml cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r769;find . -name "*_760_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
