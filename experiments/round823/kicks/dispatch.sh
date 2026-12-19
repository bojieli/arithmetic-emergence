set -eu
send(){
 host=$1;tag=$2;src=$3;shift 3
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r823 && cd /public-tools/r823 && tar xkf - && ln -s ../$src profile.npz && test -r profile.npz && sh lane.sh $*"
}
send cloudml2 weak r753/weak.npz 7 balanced .32 0
send cloudml3 mixed r813/profile.npz 1 balanced .32 0 3 balanced .32 .0003 4 balanced .32 -.0003 5 balanced .18 0 6 balanced .18 .0003 7 balanced .18 -.0003 &
send cloudml4 pure r813/profile.npz 2 balanced .32 0 3 balanced .32 .0003 4 balanced .32 -.0003 5 balanced .18 0 6 balanced .18 .0003 7 balanced .18 -.0003 &
wait
