#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml2 'mktemp -d /tmp/phase369.XXXXXXXX')
echo "$d"
function runphase {
 local gpu=$1 id=$2
 COPYFILE_DISABLE=1 tar cf - sim.cu phase.py phase.md prepare.py score.py read.py panel.py |ssh cloudml2 "mkdir '$d/$id' && cd '$d/$id' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 END=1797229380 CUDA_VISIBLE_DEVICES=$gpu PART=$id NJOB=3 && python3 prepare.py && python3 phase.py >phase$id.log"
}
runphase 0 0 & p=$!
runphase 1 1 & q=$!
runphase 3 2 & r=$!
wait $p; wait $q; wait $r
ssh cloudml2 "cd '$d' && cp */pattern* */phase*.log 0/phase.cu 0/profile16.bin 0/read.py 0/score.py . && OPENBLAS_NUM_THREADS=1 python3 read.py \$(ls pattern*.txt|sed 's/.txt//') >phase.txt && tar cf - pattern* phase.txt phase*.log phase.cu" |tar xf -
