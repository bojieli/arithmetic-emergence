for host in cloudml cloudml2 cloudml3 cloudml4;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r642 && wc -c *.raw && tail -n 1 *.txt';scp -O "$host:/public-tools/r642/*.txt" .)&
done
wait
