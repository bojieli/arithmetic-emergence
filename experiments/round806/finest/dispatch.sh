set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r806 && cd /public-tools/r806 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml2 5 tour 0 0 6 balanced 0 0 &
send cloudml3 1 tour .50 0 3 tour .30 0 4 tour .50 .0003 5 tour .50 -.0003 6 tour .30 .0003 7 tour .30 -.0003 &
send cloudml4 2 balanced .50 0 3 balanced .30 0 4 balanced .50 .0003 5 balanced .50 -.0003 6 balanced .30 .0003 7 balanced .30 -.0003 &
wait
