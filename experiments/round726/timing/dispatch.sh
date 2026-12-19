set -eu
send(){
 h=$1;shift
 tar cf - wave.cu lane.sh *.bin |mier-connect ssh "$h" -- "mkdir /public-tools/r726 && cd /public-tools/r726 && tar xkf - && sh lane.sh $*"
}
send cloudml 2 0 3 1 &
send cloudml4 6 2 &
wait
