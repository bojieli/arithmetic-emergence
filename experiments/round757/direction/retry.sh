set -eu
retry(){
 h=$1;shift
 sed 's/bash run.sh/bash run2.sh/' worker.sh >"worker$h.sh"
 tar cf - run.sh worker$h.sh|mier-connect ssh "$h" -- "cd /public-tools/r757 && mkdir fix && tar xkf - -C fix && mv fix/run.sh run2.sh && mv fix/worker$h.sh worker2.sh && set -- $*;while test \$# -gt 0;do nohup sh worker2.sh \$1 tour \$2 .08 -1 >retry\$1.log 2>&1 </dev/null & echo \$!;shift 2;done"
}
retry cloudml3 6 pair240 &
retry cloudml4 6 iso 7 pair200 &
wait
