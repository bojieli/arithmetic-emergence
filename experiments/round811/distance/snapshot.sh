set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r811 && find . -name "*.txt"|tar cf - -T -'|tar xf -
