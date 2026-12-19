set -eu
host=$1;shift
COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh -C ../../round494/moving weak.npz mixed.npz -C ../../round741/boost 0_2.bin 2_2.bin | mier-connect ssh "$host" -- "mkdir /public-tools/r764 && cd /public-tools/r764 && tar xkf - && sh lane.sh $*"
