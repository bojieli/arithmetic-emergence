#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - extra.sh refinement.md refinement.sha256|mier-connect ssh cloudml2 -- 'set -e;cd /public-tools/r1092;tar xkf -;sha256sum -c refinement.sha256;test ! -e extra.pids;while read g pid family mode;do nohup bash extra.sh "$g" "$pid" "$family" "$mode" </dev/null >extra$g.log 2>&1 & echo "$g $! $family $mode" >>extra.pids;done <pids;cat extra.pids;readlink /proc/1113064/cwd;pwd -P'
