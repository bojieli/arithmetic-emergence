set -eu
host=$1;shift
mier-connect ssh "$host" -- 'mkdir -p /public-tools/r672 && test ! -e /public-tools/r672/pids'
files=''; : >"$host.plan"
while [ $# -gt 0 ];do files="$files ${2}_${4}.bin";echo "$1 $2 $3 $4" >>"$host.plan";shift 4;done
scp -O run.cu lane.sh $files "$host:/public-tools/r672/"
args=$(tr '\n' ' ' <"$host.plan")
mier-connect ssh "$host" -- "cd /public-tools/r672 && sh lane.sh $args"
