set -eu
host=$1; shift
test "$#" -gt 0
COPYFILE_DISABLE=1 tar cf - run.cu monitor.h lane.sh worker.sh check.awk npair*.bin nsel*.bin *.check | mier-connect ssh "$host" -- "mkdir /public-tools/r709 && cd /public-tools/r709 && tar xkf - && sh lane.sh $*"
