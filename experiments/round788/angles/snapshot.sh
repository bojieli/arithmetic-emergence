set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r788 && find . -name "*_440.bin" |tar cf - -T -'|tar xf -
