set -eu
for host in cloudml3;do
 mier-connect ssh "$host" -- 'cd /public-tools/r1046;find . -name "*_720_2.txt" -o -name "*_720_2*.npy" |tar cf - -T -'|tar xf -
done
