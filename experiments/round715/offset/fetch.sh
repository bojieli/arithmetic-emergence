set -eu
mier-connect ssh cloudml -- 'cd /public-tools/r715;tar cf - *.txt'|tar xf -
mier-connect ssh cloudml4 -- 'cd /public-tools/r715;tar cf - *.txt'|tar xf -
