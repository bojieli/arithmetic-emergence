for host in cloudml cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r652 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r652/*.txt" .)&
done
wait
