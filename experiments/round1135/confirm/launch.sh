#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml3 -- 'set -eu; cd /tmp/r1135; sha256sum -c rebuilt.sha256;cd /dev/shm/r1135;test ! -e pids;for i in 0 2 3; do test "$(nvidia-smi -i "$i" --query-gpu=utilization.gpu --format=csv,noheader,nounits)" -eq 0; done;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
