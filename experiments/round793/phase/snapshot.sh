set -eu
for tag in weak mixed pure;do
 mkdir -p "$tag"
 mier-connect ssh cloudml4 -- "cd /public-tools/r793$tag && find . -name '*240.txt'|tar cf - -T -"|tar xf - -C "$tag"
done
