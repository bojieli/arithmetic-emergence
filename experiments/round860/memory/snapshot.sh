set -eu
mier-connect ssh cloudml5 -- 'cd /public-tools/r860;find . -name "*1080_2.txt" -o -name "*1080_2.npy"|tar cf - -T -'|tar xf -
