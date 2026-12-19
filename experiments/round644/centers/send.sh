set -eu
host=$1;shift
dir=../../round629/boundary
if test "$2" = .5;then dir=../../round630/native;fi
mier-connect ssh "$host" -- 'mkdir /public-tools/r644 && df -h /public-tools'
scp -O run.cu lane.sh "$dir/mixed_$4.bin" "$host:/public-tools/r644/"
mier-connect ssh "$host" -- "cd /public-tools/r644 && sh lane.sh $*"
