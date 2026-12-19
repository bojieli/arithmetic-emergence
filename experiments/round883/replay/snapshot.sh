set -eu
for host in cloudml2;do
 mier-connect ssh "$host" -- 'cd /public-tools/r883;find . -name "*_720_2.txt" -o -name "*_720_2.npy" |tar cf - -T -'|tar xf -
done
