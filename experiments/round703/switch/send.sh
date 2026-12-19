set -eu
host=$1;shift
mier-connect ssh "$host" -- 'mkdir -p /public-tools/r703'
files='';: >"$host.plan"
while [ $# -gt 0 ]; do files="$files $2.bin";echo "$1 $2 $3 $4" >>"$host.plan";shift 4;done
scp -O run.cu lane.sh basis.bin $files "$host:/public-tools/r703/"
args=$(tr '\n' ' ' <"$host.plan")
mier-connect ssh "$host" -- "cd /public-tools/r703 && sh lane.sh $args"
