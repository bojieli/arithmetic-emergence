set -eu
for h in cloudml cloudml2 cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r733 && find . -name "*.dat" -size 4160000c -print |tar cf - -T -'|tar xf -)&
done
wait
