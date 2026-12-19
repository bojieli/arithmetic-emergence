#!/bin/bash
# round420 leave-behind queue.  One of these per GPU; each is many hours of work, in priority order.
cd /public-tools/grid420
g=$1
case $g in
2) ./well.sh 2 a            > wl_a2.txt   2>&1
   ./pert2.sh 2 amp         > pt_amp.txt  2>&1
   ./pert2.sh 2 long        > pt_long.txt 2>&1
   ./trans.sh 2 4           > tr_4.txt    2>&1
   ./trans.sh 2 5           > tr_5.txt    2>&1
   ./big.sh 2 b3x           > bg_b3x.txt  2>&1 ;;
3) ./low.sh 3               > bg_low2.txt 2>&1
   ./pair.sh 3 orbit        > pr_orbit.txt 2>&1
   ./pair.sh 3 head2        > pr_head2b.txt 2>&1
   ./big.sh 3 b3            > bg_b3b.txt  2>&1 ;;
4) ./well.sh 4 b            > wl_b2.txt   2>&1
   ./well.sh 4 c            > wl_c2.txt   2>&1
   ./big.sh 4 b4            > bg_b4.txt   2>&1
   ./pair.sh 4 d4pair       > pr_d4pair.txt 2>&1
   ./big.sh 4 b2            > bg_b2b.txt  2>&1 ;;
esac
echo QUEUEDONE $g
