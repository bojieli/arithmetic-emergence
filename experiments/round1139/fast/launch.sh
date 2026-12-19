#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml2 -- 'set -eu; cd /dev/shm/r1139; sha256sum -c frozen.sha256;cd /dev/shm/r1139;test ! -e pids; test "$(nvidia-smi -i 0 --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
