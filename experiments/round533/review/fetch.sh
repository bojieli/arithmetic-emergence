set -eu
for host in cloudml2 cloudml3;do
 mier-connect ssh "$host" -- 'date; OPENBLAS_NUM_THREADS=1 python3 -' < read.py > "$host.txt"
done
mier-connect ssh cloudml3 -- "python3 -" < blocks.py > blocks.txt
