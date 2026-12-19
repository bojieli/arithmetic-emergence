set -eu
send(){
 host=$1;shift
 tar cf - tour.bin rotor.bin xy.bin move.cu init.py run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r789 && cd /public-tools/r789 && tar xkf - && ln -s ../r753/weak.npz . && sh lane.sh $*"
}
send cloudml5 2 xy pair200 .04 3 xy pair320 .04 &
send cloudml3 4 tour pair200 .04 5 tour pair320 .04 6 rotor pair200 .04 7 rotor pair320 .04 &
wait
