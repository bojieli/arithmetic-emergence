set -eu
mier-connect ssh cloudml5 'cd /public-tools/r613; tar -cf - compact run.log fine.log'|tar -xf -
tail run.log
