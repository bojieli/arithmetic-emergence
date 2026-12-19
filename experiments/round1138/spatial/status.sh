#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for host in cloudml cloudml2;do
 if [[ $host == cloudml ]]; then gpu=3;tag=rest;else gpu=4;tag=axial;fi
 mier-connect ssh "$host" -- "set -eu;cd /dev/shm/r1138
 now=\$(date +%s)
 t=\$(grep '^t=' $tag.log|tail -1|cut -d= -f2)
 if test -e $tag.bin;then file=$tag.bin;state=done;else file=$tag.tmp;state=running;fi
 if test \$state = running && ! kill -0 \$(awk '{print \$3}' pids) 2>/dev/null;then state=failed;fi
 printf '%s %s %s %s %s %s ' \$now $host $tag \$t \$state \$(stat -c %s \$file)
 nvidia-smi -i $gpu --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits | tr -d ','"
done
