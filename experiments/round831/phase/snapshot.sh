set -eu
for host in cloudml2 cloudml3 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r831;find . -name "*_720_2.txt" |tar cf - -T -'|tar xf -
done
