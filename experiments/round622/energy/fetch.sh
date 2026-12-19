for host in cloudml cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r622 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r622/*.txt" .)&
done
wait
