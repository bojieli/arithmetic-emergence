for host in cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r664 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r664/*.txt" .)&
done
wait
