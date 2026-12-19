set -eu
send(){
 h=$1;shift
 tar cf - wave.cu lane.sh *.bin |mier-connect ssh "$h" -- "mkdir /public-tools/r721 && cd /public-tools/r721 && tar xkf - && sh lane.sh $*"
}
send cloudml3 1 0 3 1 &
send cloudml4 5 2 &
wait
