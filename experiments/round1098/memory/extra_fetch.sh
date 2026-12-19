set -eu
mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098;for a in native dilation abelian generic;do test "$(wc -l < "$a.more")" = 802 || exit 1; done; tar czf - *.more *.queue extra' >extra.tar.gz
test -s extra.tar.gz
tar xzf extra.tar.gz
