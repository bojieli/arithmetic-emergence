set -eu
mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098;for i in 0 1 2 3;do test "$(wc -l < "back$i.out")" = 401 || exit 1;done;tar czf - back?.out back?.err backpids' >back.tar.gz
test -s back.tar.gz
tar xzf back.tar.gz
