set -eu
for h in cloudml3 cloudml5;do
 mier-connect ssh "$h" -- 'cd /public-tools/r779;find . -name "*_720_2.txt" |tar cf - -T -'|tar xf -
done
