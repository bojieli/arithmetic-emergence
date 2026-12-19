set -eu
for h in cloudml2 cloudml3 cloudml5;do
 mier-connect ssh "$h" -- 'cd /public-tools/r799 && find . -name "*480.txt" -o -name "*480.log"|tar cf - -T -'|tar xf -
done
