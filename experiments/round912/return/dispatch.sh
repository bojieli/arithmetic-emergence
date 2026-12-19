set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r912 && cd /public-tools/r912 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && test -r mixed.npz && $*"
}
send cloudml4 'prior=r899 sh lane.sh 3 48 mw240 .04 && (nohup sh worker.sh 1 48 ww240 .04 r784 </dev/null >gpu1.log 2>&1 & echo $! >>pids)'
send cloudml3 'prior=r893 sh lane.sh 0 48 mw300 .04 1 48 ww300 .04 2 -48 mw240 .04 3 -48 ww240 .04 6 -48 mw300 .04 7 -48 ww300 .04'
