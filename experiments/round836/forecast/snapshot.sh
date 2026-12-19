set -eu
for host in cloudml2 cloudml3;do
 mier-connect ssh "$host" -- 'cd /public-tools/r836;find . -name "*_720_2.txt" |tar cf - -T -'|tar xf -
done
