for host in cloudml cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r647 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r647/*.txt" .)&
done
wait
