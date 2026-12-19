for host in cloudml cloudml2 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r643 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r643/*.txt" .)&
done
wait
