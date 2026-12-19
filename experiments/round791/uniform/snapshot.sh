set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r791;find . -name "*_720_2.txt" |tar cf - -T -'|tar xf -
