#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml3 -- 'set -eu; cd /tmp/r1126; sha256sum -c frozen.sha256;cd /dev/shm/r1126;test ! -e pids; test "$(nvidia-smi -i 7 --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
