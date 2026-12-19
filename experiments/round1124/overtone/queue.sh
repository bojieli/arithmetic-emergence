#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - extra extra.sh | mier-connect ssh cloudml2 -- 'set -eu;cd /tmp/r1124;tar xf -;test ! -e extra.pids;df -h .;nvidia-smi -i 3 --query-gpu=index,memory.free --format=csv;while read gpu tag args;do parent=$(grep "^$gpu " pids|cut -d" " -f3);nohup bash extra.sh "$gpu" "$parent" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>extra.pids;done <extra;cat extra.pids'
