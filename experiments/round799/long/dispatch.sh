set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r799 && cd /public-tools/r799 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml5 1 tour 0 1 2 tour .30 1 3 tour .50 1 &
send cloudml3 1 balanced .50 1 &
send cloudml2 3 balanced 0 1 2 balanced .30 1 &
wait
