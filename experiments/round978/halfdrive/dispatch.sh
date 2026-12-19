set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r978 && cd /public-tools/r978 && tar xkf - && ln -s ../r938/*.npz ../r938/2_2.bin . && test -r pure.npz && prior=r948 sh lane.sh $*"
}
send cloudml5 0 pair m200 .04 1 inverse m200 .04 2 pair p200 .04
send cloudml4 1 inverse p200 .04 3 pair l200 .04
mier-connect ssh cloudml5 -- 'cd /public-tools/r978 && prior=r969 sh lane.sh 3 inverse l200 .04'
