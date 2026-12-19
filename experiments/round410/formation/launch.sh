#!/bin/bash
# launch.sh stage slots...   slot 0-2 = cloudml2 gpus 5,6,7 ; slot 3-7 = cloudml3 gpus 0,1,5,6,7
stage=$1; shift
G=(5 6 7 0 1 5 6 7)
for s in "$@"; do
 if [ $s -lt 3 ]; then h=cloudml2; d=/tmp/r410; else h=cloudml3; d=/public-tools/r410; fi
 scp -q jobs_${stage}_$s.txt form.py runq.py $h:$d/
 ssh -n $h "cd $d; nohup python3 runq.py ${G[$s]} jobs_${stage}_$s.txt > q_${stage}_$s.out 2>&1 < /dev/null &"
done
