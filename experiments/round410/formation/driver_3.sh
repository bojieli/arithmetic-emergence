#!/bin/bash
cd /public-tools/r410
while pgrep -f "runq.py 0 jobs_" > /dev/null; do sleep 60; done
exec python3 runq.py 0 jobs_q8_3.txt
