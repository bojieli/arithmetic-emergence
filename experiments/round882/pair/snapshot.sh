set -eu
for host in cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r882;find . -name "*_720_2.txt" -o -name "*_720_2.npy" |tar cf - -T -'|tar xf -
done
