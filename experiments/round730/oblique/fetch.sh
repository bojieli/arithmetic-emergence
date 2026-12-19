set -eu
for h in cloudml cloudml2;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r730;tar cf - *.dat'|tar xf -)&
done
wait
