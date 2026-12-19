for host in cloudml cloudml2 cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r630 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r630/*.txt" .)&
done
wait
