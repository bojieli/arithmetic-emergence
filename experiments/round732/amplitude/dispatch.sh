set -eu
host=$1;shift
test "$#" -ge 2
tar cf - fly.cu lane.sh worker.sh lane?.txt [012]_[12].bin | mier-connect ssh "$host" -- "mkdir /public-tools/r732 && cd /public-tools/r732 && tar xkf - && sh lane.sh $*"
