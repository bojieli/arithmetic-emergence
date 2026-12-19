for host in cloudml cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r663 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r663/*.txt" .)&
done
wait
