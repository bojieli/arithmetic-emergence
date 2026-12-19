set -eu
send(){
 h=$1;src=$2;shift 2
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r824 && cd /public-tools/r824 && tar xkf - && ln -s ../$src profile.npz && test -r profile.npz && sh lane.sh $1 balanced .30 0 $2 balanced .30 .0003 $3 balanced .30 -.0003"
}
send cloudml2 r753/weak.npz 6 4 7 &
send cloudml3 r813/profile.npz 3 4 5 &
send cloudml4 r813/profile.npz 2 3 4 &
wait
