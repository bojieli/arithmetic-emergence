set -eu
for h in cloudml cloudml2 cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r753;find . -name "*_320_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
