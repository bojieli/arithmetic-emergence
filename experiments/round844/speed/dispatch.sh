set -eu
send(){
 host=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r844 && cd /public-tools/r844 && tar xkf - && ln -s ../r753/weak.npz profile.npz && test -r profile.npz && sh lane.sh $*"
}
send cloudml3 4 balanced .48 0 5 balanced .40 0 &
send cloudml2 7 balanced .25 0 4 balanced .10 0 &
wait
