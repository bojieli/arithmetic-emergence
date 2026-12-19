set -eu
send(){
 h=$1;shift
 tar cf - plane.cu lane.sh init.bin |mier-connect ssh "$h" -- "mkdir /public-tools/r724 && cd /public-tools/r724 && tar xkf - && sh lane.sh $*"
}
send cloudml3 0 00 1 01 3 10 &
send cloudml4 0 20 5 21 7 30 &
send cloudml5 1 40 &
wait
