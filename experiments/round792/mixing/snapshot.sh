set -eu
mier-connect ssh cloudml4 -- 'cd /public-tools/r792 && find . -name "*240.txt"|tar cf - -T -'|tar xf -
