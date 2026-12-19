set -eu
send(){
 h=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r814 && cd /public-tools/r814 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml2 4 balanced .50 0 5 balanced .50 .0003 6 balanced .50 -.0003
