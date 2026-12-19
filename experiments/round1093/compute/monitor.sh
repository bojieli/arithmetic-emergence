for x in cloudml3 cloudml2; do mier-connect ssh "$x" -- 'cd /dev/shm/arithmetic-r1093 && for f in ?.log; do echo "$f";tail -4 "$f";done'; done
