#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
shasum -a 256 extra.md extra extra.sh >extra.sha256
COPYFILE_DISABLE=1 tar cf - extra.md extra extra.sh extra.sha256 | mier-connect ssh cloudml2 -- 'set -eu;cd /tmp/r1103;tar xf -;sha256sum -c extra.sha256;test ! -e extra.pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;while read gpu tag args;do parent=$(grep "^$gpu " pids | cut -d" " -f3);nohup bash extra.sh "$gpu" "$parent" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>extra.pids;done <extra;cat extra.pids'
