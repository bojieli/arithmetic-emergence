set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r809 && cd /public-tools/r809 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml2 4 tour 0 10 5 tour .30 10 6 tour .50 10 &
send cloudml3 3 tour 0 01 7 tour .30 01 1 tour .50 01 4 tour 0 22 5 tour .30 22 6 tour .50 22 &
send cloudml4 2 balanced 0 10 3 balanced .30 10 4 balanced .50 10 5 balanced 0 01 6 balanced .30 01 7 balanced .50 01 &
wait
