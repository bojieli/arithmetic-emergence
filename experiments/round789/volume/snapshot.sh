set -eu
for h in cloudml3 cloudml5;do
 mier-connect ssh "$h" -- 'cd /public-tools/r789 && find . -name "*.txt"|tar cf - -T -'|tar xf -
done
