set -eu
for host in cloudml3 cloudml2 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r888;find . -name "*_1080_2.txt" -o -name "*_1080_2.npy" |tar cf - -T -'|tar xf -
done
