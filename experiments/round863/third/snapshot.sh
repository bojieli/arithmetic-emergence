set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r863;find . -name "*1080_2.txt" -o -name "*1080_2.npy"|tar cf - -T -'|tar xf -
