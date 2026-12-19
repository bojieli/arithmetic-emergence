for host in cloudml cloudml2 cloudml3;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r635 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r635/*.txt" .)&
done
wait
