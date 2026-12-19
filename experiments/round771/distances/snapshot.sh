set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r771;find . -name "*_760_2.txt" |tar cf - -T -'|tar xf -
