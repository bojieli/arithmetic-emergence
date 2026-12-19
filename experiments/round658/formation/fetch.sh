for host in cloudml cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r658 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r658/*.txt" .)&
done
wait
