set -eu
for host in cloudml3 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r821 && find . -name "*240.txt" -o -name "*240.log"|tar cf - -T -'|tar xf -
done
