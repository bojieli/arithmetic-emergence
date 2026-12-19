set -eu
mier-connect ssh cloudml4 -- 'cd /public-tools/r862;find . -name "*724_2.txt" -o -name "*724_2.npy"|tar cf - -T -'|tar xf -
