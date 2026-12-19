for host in cloudml cloudml2 cloudml3;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r637 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r637/*.txt" .)&
done
wait
