#!/bin/bash
# chain.sh slots... : after existing queues on that GPU finish, run jobs_q8 on it
G=(5 6 7 0 1 5 6 7)
for s in "$@"; do
 if [ $s -lt 3 ]; then h=cloudml2; d=/tmp/r410; else h=cloudml3; d=/public-tools/r410; fi
 scp -q jobs_q8_$s.txt genq8.py $h:$d/
 ssh -n $h "cd $d; nohup bash -c 'while pgrep -f \"runq.py ${G[$s]} jobs_(s|e|c)\" >/dev/null; do sleep 60; done; python3 runq.py ${G[$s]} jobs_q8_$s.txt' > q8_$s.out 2>&1 < /dev/null &"
done
