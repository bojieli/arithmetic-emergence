set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r728;tar cf - *.dat'|tar xf -)&
done
wait
