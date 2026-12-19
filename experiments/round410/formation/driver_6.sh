#!/bin/bash
cd /public-tools/r410
while pgrep -f "runq.py 6 jobs_" > /dev/null; do sleep 60; done
exec python3 runq.py 6 jobs_q8_6.txt
