set -eu
send(){
 h=$1;shift
 tar cf - plane.cu lane.sh init.bin |mier-connect ssh "$h" -- "mkdir /public-tools/r723 && cd /public-tools/r723 && tar xkf - && sh lane.sh $*"
}
send cloudml3 1 00 01 3 10 30 &
send cloudml4 0 20 21 5 40 50 &
wait
