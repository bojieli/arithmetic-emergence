set -eu
for host in cloudml2 cloudml3;do
 mier-connect ssh "$host" -- 'date; OPENBLAS_NUM_THREADS=1 python3 -' < read.py > "$host.txt"
done
mier-connect ssh cloudml3 -- 'cd /public-tools/grid420 && PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 python3 -' < grid.py > grid.txt
for host in cloudml2 cloudml3;do
 mier-connect ssh "$host" -- 'OPENBLAS_NUM_THREADS=1 python3 -' <timing.py
done >timing.txt
