set -eu
for h in cloudml2 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r758;find . -name "*_440_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
