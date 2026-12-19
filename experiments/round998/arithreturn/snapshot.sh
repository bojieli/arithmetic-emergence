set -eu
for host in cloudml4 cloudml5;do
 mier-connect ssh "$host" -- 'cd /public-tools/r998;find . -name "*_960_2.txt" -o -name "*_960_2*.npy" |tar cf - -T -'|tar xf -
done
