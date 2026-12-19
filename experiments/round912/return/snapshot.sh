set -eu
for host in cloudml3 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r912;find . -name "*_1020_2.txt" -o -name "*_1020_2.npy" |tar cf - -T -'|tar xf -
done
