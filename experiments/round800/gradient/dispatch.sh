set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r800 && cd /public-tools/r800 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml3 1 tour 0 .0003 3 tour 0 -.0003 4 tour .30 .0003 5 tour .30 -.0003 6 tour .50 .0003 7 tour .50 -.0003 &
send cloudml4 2 balanced 0 .0003 3 balanced 0 -.0003 4 balanced .30 .0003 5 balanced .30 -.0003 6 balanced .50 .0003 7 balanced .50 -.0003 &
wait
