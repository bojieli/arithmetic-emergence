set -eu
send(){
 host=$1;shift
 tar cf - paths.npz label.bin tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r821 && cd /public-tools/r821 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml3 3 seed00 0 .04 4 seed01 0 .04 5 seed10 0 .04 6 seed11 0 .04 7 seed20 0 .04 &
send cloudml4 7 seed21 0 .04 &
wait
