set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/clk379.XXXXXXXX')
paths=$(cat ../relax/host? ../relax/queue?| tr '\n' ' ')
COPYFILE_DISABLE=1 tar cf - score.py -C ../../round373/strong run.py t1_12_125_0_0.json t1_12_125_0_0.dat t1_12_125_22_3.json t1_12_125_22_3.dat t1_12_125_31_3.json t1_12_125_31_3.dat | ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 score.py . $paths $(cat ../relax/queue1)/n* $(cat ../relax/queue2)/n*" > snapshot.tmp
mv snapshot.tmp snapshot.txt
cp snapshot.txt "snapshot-$(date -u +%Y%m%d-%H%M%S).txt"
ssh cloudml "cd /dev/shm && test -d '$d' && rm -r '$d'"
cat snapshot.txt
