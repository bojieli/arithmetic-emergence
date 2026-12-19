set -eu
host=$1;shift
dir=../../round629/boundary
if test "$2" = .5;then dir=../../round630/native;fi
mier-connect ssh "$host" -- 'mkdir /public-tools/r655 && df -h /public-tools'
scp -O run.cu lane.sh "$dir/weak_$4.bin" "$host:/public-tools/r655/"
mier-connect ssh "$host" -- "cd /public-tools/r655 && sh lane.sh $*"
