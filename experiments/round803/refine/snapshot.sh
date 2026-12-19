set -eu
for host in cloudml2 cloudml5;do
 mier-connect ssh "$host" -- 'cd /public-tools/r803;find . -name "*_720_2.txt" |tar cf - -T -'|tar xf -
done
