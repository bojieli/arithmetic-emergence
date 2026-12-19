#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
shasum -a 256 -c frozen.sha256
shasum -a 256 five.cu lane.sh plan >launch.sha256
COPYFILE_DISABLE=1 tar cf - lane.sh plan launch.sha256 | mier-connect ssh cloudml2 -- 'set -eu; cd /tmp/r1103; tar xf -; sha256sum -c launch.sha256; test ! -e pids; df -h .; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv; while read gpu tag args; do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>pids; done <plan;cat pids'
