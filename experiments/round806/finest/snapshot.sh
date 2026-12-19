set -eu
for h in cloudml2 cloudml3 cloudml4;do
 mier-connect ssh "$h" -- 'cd /public-tools/r806 && find . -name "*240.txt"|tar cf - -T -'|tar xf -
done
