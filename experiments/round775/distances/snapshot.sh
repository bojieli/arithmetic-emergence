set -eu
mier-connect ssh cloudml4 -- 'cd /public-tools/r775;find . -name "*_760_2.txt" |tar cf - -T -'|tar xf -
