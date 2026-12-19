set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round383/bands/host1) $(cat ../../round383/bands/host2)" < check.py >results.tmp
mv results.tmp results.txt
cat results.txt
d=$(ssh cloudml 'mktemp -d /dev/shm/audit384.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - compare.py results.txt source.txt |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 compare.py" >compared.txt
cat compared.txt
