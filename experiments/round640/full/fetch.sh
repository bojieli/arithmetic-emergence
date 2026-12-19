for host in cloudml2 cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r640 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r640/*.txt" .)&
done
wait
