#!/bin/bash
set -euo pipefail
COPYFILE_DISABLE=1 tar cf - plan repaired.sha256 repair.sh |mier-connect ssh cloudml3 -- 'set -eu;cd /tmp/r1135;test -e old.plan || cp plan old.plan; tar xf -;sha256sum -c repaired.sha256;cd /dev/shm/r1135;test ! -e static.tmp;test ! -e static.bin;test "$(nvidia-smi -i 2 --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0; nohup bash lane.sh 2 static 8000 1 .025 0 1 0 0 </dev/null >static.log 2>&1 & echo "2 static $!" >> pids;cat pids'
