set -eu
for h in cloudml cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r763;find . -name "*_440_2.txt" |tar cf - -T -'|tar xf -)&
done
wait
