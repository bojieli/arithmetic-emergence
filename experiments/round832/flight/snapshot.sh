set -eu
for h in cloudml2;do
 mier-connect ssh "$h" -- 'cd /public-tools/r832 && find . -name "*480.txt" -o -name "*480.log"|tar cf - -T -'|tar xf -
done
