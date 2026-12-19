set -eu
for host in cloudml2 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r1056;find . -name "*_960_2.txt" -o -name "*_960_2*.npy" |tar cf - -T -'|tar xf -
done
