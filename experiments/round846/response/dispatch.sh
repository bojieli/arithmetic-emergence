set -eu
send(){
 host=$1;prior=$2;shift 2
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r846 && cd /public-tools/r846 && tar xkf - && ln -s ../r753/weak.npz profile.npz && test -r profile.npz && prior=$prior sh lane.sh $*"
}
send cloudml2 r824 6 balanced .48 .0003
mier-connect ssh cloudml2 -- "cd /public-tools/r846 && prior=r844 sh -s 4 balanced .40 .0003 7 balanced .40 -.0003" < add.sh
send cloudml4 r824 2 balanced .48 -.0003
