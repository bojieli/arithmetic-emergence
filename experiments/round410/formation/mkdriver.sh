#!/bin/bash
# mkdriver.sh : write per-slot driver scripts that wait for current queues on that GPU then run jobs_q8_<slot>
G=(5 6 7 0 1 5 6 7)
for s in 0 1 2 3 4 5 6 7; do
 if [ $s -lt 3 ]; then d=/tmp/r410; else d=/public-tools/r410; fi
 cat > driver_$s.sh <<EOS
#!/bin/bash
cd $d
while pgrep -f "runq.py ${G[$s]} jobs_" > /dev/null; do sleep 60; done
exec python3 runq.py ${G[$s]} jobs_q8_$s.txt
EOS
done
