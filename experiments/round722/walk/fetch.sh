set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r722;tar cf - *.dat'|tar xf -)&
done
wait
