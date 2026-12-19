for host in cloudml cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r665 && tar cf - *_.05.txt' | tar xf -)&
done
wait
wc -l *_.05.txt
