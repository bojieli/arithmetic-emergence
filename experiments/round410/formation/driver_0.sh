#!/bin/bash
cd /tmp/r410
while pgrep -f "runq.py 5 jobs_" > /dev/null; do sleep 60; done
exec python3 runq.py 5 jobs_q8_0.txt
