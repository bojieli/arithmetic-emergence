for host in cloudml cloudml2 cloudml3 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r623 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r623/*.txt" .)&
done
wait
