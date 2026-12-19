set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r794;find . -name "*_720_1.txt" |tar cf - -T -'|tar xf -
