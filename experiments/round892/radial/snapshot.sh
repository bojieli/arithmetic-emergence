set -eu
for host in cloudml4 cloudml2;do
 mier-connect ssh "$host" -- 'cd /public-tools/r892;find . -name "*_724_1.txt" -o -name "*_724_1.npy" |tar cf - -T -'|tar xf -
done
