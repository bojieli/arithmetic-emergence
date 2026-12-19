#!/bin/bash
set -euo pipefail
mier-connect ssh cloudml3 -- 'set -eu; cd /tmp/r1125; sha256sum -c freeze.sha256;cd /dev/shm/r1125;test ! -e pids;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >> pids;done < plan;cat pids'
