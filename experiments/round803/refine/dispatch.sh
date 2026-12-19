set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh|mier-connect ssh "$host" -- 'mkdir /public-tools/r803 && cd /public-tools/r803 && tar xkf - && ln -s ../r764/weak.npz ../r764/mixed.npz ../r753/2_2.bin . && sh lane.sh '"$*"
}
send cloudml2 0 uniform mw200 .04 1 uniform m200 .04 2 uniform ww200 .04 3 uniform l200 .04 &
send cloudml5 0 uniform mw200 .02 1 uniform m200 .02 2 uniform ww200 .02 3 uniform l200 .02 &
wait
