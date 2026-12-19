set -eu
mier-connect ssh cloudml -- 'cd /public-tools/r712;tar cf - *.txt'|tar xf -
mier-connect ssh cloudml2 -- 'cd /public-tools/r712;tar cf - *.txt'|tar xf -
