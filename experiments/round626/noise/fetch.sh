for host in cloudml cloudml2 cloudml3 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r626 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r626/*.txt" .)&
done
wait
