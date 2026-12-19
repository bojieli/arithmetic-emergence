set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r802 && cd /public-tools/r802 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml3 3 tour 0 0 4 tour .15 0 5 tour .30 0 6 tour .42 0 7 tour .50 0 &
send cloudml4 2 balanced 0 0 3 balanced .15 0 4 balanced .30 0 5 balanced .42 0 6 balanced .50 0 &
wait
