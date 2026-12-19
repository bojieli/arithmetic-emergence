set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r691;tar cf - */*.txt'|tar xf - --strip-components=1)&
done
wait
