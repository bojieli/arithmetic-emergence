set -eu
send(){
 host=$1;shift
 tar cf - *.bin init.py reduce.py move.cu run.sh lane.sh worker.sh|mier-connect ssh "$host" -- "mkdir /public-tools/r855 && cd /public-tools/r855 && tar xkf - && ln -s ../r840/weak.npz profile.npz && test -r profile.npz && sh lane.sh $*"
}
send cloudml2 6 balanced .48 .0003 5 balanced .48 -.0003 &
send cloudml3 0 balanced .40 .0003 2 balanced .40 -.0003 &
wait
