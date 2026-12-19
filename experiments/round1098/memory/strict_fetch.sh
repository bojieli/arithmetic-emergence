set -eu
mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098;for i in 0 1 2 3;do test "$(wc -l < "strict$i.out")" = 401 || exit 1;done;tar czf - strict?.out strict?.err strictpids' >strict.tar.gz
test -s strict.tar.gz
tar xzf strict.tar.gz
