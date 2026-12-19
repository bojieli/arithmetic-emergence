#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml3 -- 'set -eu; cd /tmp/r1159b; sha256sum -c frozen.sha256;cd /dev/shm/r1159b;test ! -e pids; for i in 7; do test "$(nvidia-smi -i "$i" --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0;done;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
