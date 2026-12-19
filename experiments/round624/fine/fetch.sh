for host in cloudml cloudml4 cloudml3;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r624 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r624/*.txt" .)&
done
wait
