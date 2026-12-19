set -eu
send(){
 h=$1;shift
 tar cf - wave.cu lane.sh *.bin |mier-connect ssh "$h" -- "mkdir /public-tools/r722 && cd /public-tools/r722 && tar xkf - && sh lane.sh $*"
}
send cloudml3 1 0 1 3 2 3 &
send cloudml4 0 4 5 5 6 7 &
wait
