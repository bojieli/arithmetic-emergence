set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r805 && cd /public-tools/r805 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml3 1 tour .50 .00015 3 tour .50 -.00015 4 tour .50 .000075 5 tour .50 -.000075 6 tour .30 .00015 7 tour .30 -.00015 &
send cloudml4 2 tour .30 .000075 3 tour .30 -.000075 4 balanced .50 .00015 5 balanced .50 -.00015 6 balanced .50 .000075 7 balanced .50 -.000075 &
wait
