set -eu
for host in cloudml2 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r924;find . -name "*_720_1.txt" -o -name "*_720_1.npy" |tar cf - -T -'|tar xf -
done
