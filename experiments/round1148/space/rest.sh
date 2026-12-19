#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml3 -- 'set -eu; cd /tmp/r1148; sha256sum -c frozen.sha256;cd /dev/shm/r1148;test ! -e rest.log; for i in 2; do test "$(nvidia-smi -i "$i" --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0;done;while read gpu tag args;do if test "$gpu" -ne 2;then continue;fi;nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
