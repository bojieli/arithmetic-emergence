for host in cloudml cloudml2 cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r646 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r646/*.txt" .)&
done
wait
