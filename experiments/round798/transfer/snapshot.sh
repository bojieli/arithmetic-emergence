set -eu
for tag in mixed pure;do
 mkdir -p "$tag"
 mier-connect ssh cloudml4 -- "cd /public-tools/r798$tag && find . -name '*240.txt' -o -name '*240.log'|tar cf - -T -"|tar xf - -C "$tag"
done
