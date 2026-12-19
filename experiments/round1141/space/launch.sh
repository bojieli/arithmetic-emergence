#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml3 -- 'set -eu; cd /tmp/r1141; sha256sum -c frozen.sha256;cd /dev/shm/r1141;test ! -e pids; for i in 5 7; do test "$(nvidia-smi -i "$i" --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0;done;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
