set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r790 && find . -name "*.txt"|tar cf - -T -'|tar xf -
