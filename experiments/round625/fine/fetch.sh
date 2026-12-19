for host in cloudml cloudml4 cloudml2;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r625 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r625/*.txt" .)&
done
wait
