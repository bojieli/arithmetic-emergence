#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml -- 'set -eu; cd /dev/shm/r1172f; sha256sum -c frozen.sha256;cd /dev/shm/r1172f;test ! -e pids; for i in 1; do test "$(nvidia-smi -i "$i" --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0;done;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
