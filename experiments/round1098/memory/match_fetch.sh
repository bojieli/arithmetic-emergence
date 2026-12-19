set -eu
mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098;for a in 10981 10982;do for b in 1 -1;do test "$(wc -l < "$a.$b.result")" = 1604 || exit 1; done; done; tar czf - *.result *.match pairs' >matched.tar.gz
test -s matched.tar.gz
tar xzf matched.tar.gz
