set -eu
send(){
 host=$1;shift
 tar cf - label.bin tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r818 && cd /public-tools/r818 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh $*"
}
send cloudml3 3 walk0 0 .04 4 walk0 .50 .04 5 walk1 0 .04 6 walk1 .50 .04 7 balanced 0 .04 &
send cloudml4 3 walk2 0 .04 4 walk2 .50 .04 5 walk3 0 .04 6 walk3 .50 .04 7 balanced .50 .02 &
wait
