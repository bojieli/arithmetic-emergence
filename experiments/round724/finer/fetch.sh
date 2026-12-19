set -eu
for h in cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r724;tar cf - *.dat'|tar xf -)&
done
wait
