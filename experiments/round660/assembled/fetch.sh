for host in cloudml cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r660 && wc -l *.txt && cat gpu*.log';scp -O "$host:/public-tools/r660/*.txt" .)&
done
wait
