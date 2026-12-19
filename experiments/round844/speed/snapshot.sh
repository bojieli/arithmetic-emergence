set -eu
for h in cloudml2 cloudml3;do
 mier-connect ssh "$h" -- 'cd /public-tools/r844 && find . -name "*240.txt" -o -name "*240.log"|tar cf - -T -'|tar xf -
done
