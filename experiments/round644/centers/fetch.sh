for host in cloudml cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r644 && wc -c *.raw && tail -n 1 *.txt';scp -O "$host:/public-tools/r644/*.txt" .)&
done
wait
