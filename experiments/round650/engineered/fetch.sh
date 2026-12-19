for host in cloudml2 cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r650 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r650/*.txt" .)&
done
wait
