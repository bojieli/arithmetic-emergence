set -eu
host=$1;shift
tar cf - charge.cu lane.sh init.bin random66514.bin|mier-connect ssh "$host" -- "mkdir /public-tools/r687 && cd /public-tools/r687 && tar xkf - && sh lane.sh $*"
