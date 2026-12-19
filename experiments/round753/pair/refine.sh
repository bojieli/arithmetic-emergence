set -eu
sh send.sh cloudml 0 tour pair200 .02 1 tour pair240 .02 2 tour iso .02 3 tour scale200 .02 >launch1.log 2>&1 &
mier-connect ssh cloudml2 -- 'cd /public-tools/r753;for spec in "2 scale240" "3 raw200";do set -- $spec;nohup sh worker.sh "$1" tour "$2" .02 >gpu$1.log 2>&1 </dev/null & echo "$1 $! tour $2 .02" >>pids;done;tail -2 pids' &
wait
