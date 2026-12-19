set -eu
mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098;for a in native dilation abelian generic;do test "$(wc -l < "$a.txt")" = 7218 || exit 1; done; tar czf - *.txt *.log pids' >archive.tar.gz
test -s archive.tar.gz
tar xzf archive.tar.gz
