set -eu
h=$1;shift
tar cf - lane.sh wave.cu |mier-connect ssh "$h" -- "mkdir /public-tools/r720 && cd /public-tools/r720 && tar xkf - && sh lane.sh $*"
