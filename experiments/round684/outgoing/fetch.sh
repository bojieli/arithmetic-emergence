set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r684 && tar cf - fast_*.txt gaussian_1e-05.txt boost.txt weak_1e-05.txt' |tar xf -
