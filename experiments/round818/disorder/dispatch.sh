set -eu
send(){
 host=$1;shift
 tar cf - label.bin tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r818 && cd /public-tools/r818 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml2 7 balanced .50 .04
