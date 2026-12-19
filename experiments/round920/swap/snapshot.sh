set -eu
for host in cloudml2 cloudml4 cloudml5;do
 mier-connect ssh "$host" -- 'cd /public-tools/r920;find . -name "*_1080_2.txt" -o -name "*_1080_2.npy" |tar cf - -T -'|tar xf -
done
