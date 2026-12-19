set -eu
send_spacing(){
 host=$1; shift
 echo "$host"
 COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1089 && ln -s /dev/shm/arithmetic-r1089 /public-tools/r1089 && cd /public-tools/r1089 && tar xkf - && ln -s /public-tools/r1082/mixed.npz /public-tools/r1082/2_2.bin . && test -s mixed.npz && test -s 2_2.bin && sh lane.sh $*"
}
send_spacing cloudml 3 120 .02 2 rest 980
send_spacing cloudml3 1 200 .02 2 high 960 6 120 .02 2 high 960 7 80 .02 2 high 960 5 120 .04 1 rest 980
send_spacing cloudml2 0 120 .04 1 high 960
