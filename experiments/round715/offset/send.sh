set -eu
h=$1;shift
tar cf - lane.sh run.cu init.bin|mier-connect ssh "$h" -- "mkdir /public-tools/r715 && cd /public-tools/r715 && tar xkf - && sh lane.sh $*"
