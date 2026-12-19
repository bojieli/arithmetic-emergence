set -eu
for host in cloudml2 cloudml3;do
 lanes=0
 if [ "$host" = cloudml3 ]; then lanes='1 2 3';fi
 tar cf - analyze.py decode.py|mier-connect ssh "$host" -- "set -eu; cd /dev/shm/r1094;tar xf -;wc -l lane*.log;for lane in $lanes; do test \"\$(wc -l <lane\$lane.log)\" = 48;nohup env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 analyze.py \$lane >an\$lane.log 2>&1 </dev/null & echo \$!;done"
done
