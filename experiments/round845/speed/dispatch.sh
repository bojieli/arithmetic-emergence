set -eu
send(){
 host=$1;prior=$2;shift 2
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r845 && cd /public-tools/r845 && tar xkf - && ln -s ../r813/profile.npz profile.npz && test -r profile.npz && prior=$prior sh lane.sh $*"
}
send cloudml4 r824 3 balanced .48 0 4 balanced .40 0 &
send cloudml3 r844 4 balanced .48 0 5 balanced .40 0 &
wait
