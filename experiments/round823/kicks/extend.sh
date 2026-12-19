set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r823 && set -- 0 .32 .0003 1 .32 -.0003 2 .18 0 3 .18 .0003 5 .18 -.0003;while [ $# -gt 0 ];do nohup sh worker.sh "$1" balanced "$2" "$3" </dev/null >gpu$1.log 2>&1 & echo "$1 $! $2 $3" >>more; shift 3;done;cat more'
