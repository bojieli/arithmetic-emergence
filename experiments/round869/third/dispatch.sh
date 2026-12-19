set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh -C ../../round494/moving pure.npz |mier-connect ssh "$host" -- "mkdir /public-tools/r869 && cd /public-tools/r869 && tar xkf - && ln -s ../r840/2_2.bin . && sh lane.sh $*"
}
send cloudml4 5 pulse p200 .04 6 reverse p200 .04 7 early p200 .04 &
send cloudml2 0 weak p200 .04 1 opposite p200 .04 2 late p200 .04 &
wait
