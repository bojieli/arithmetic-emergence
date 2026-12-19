set -eu
send(){
 host=$1;prior=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r993 && ln -s /dev/shm/arithmetic-r993 /public-tools/r993 && cd /public-tools/r993 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/mixed.npz /public-tools/r969/pure.npz /public-tools/r969/2_2.bin . && test -r pure.npz && test -r 2_2.bin && prior=$prior sh lane.sh $*"
}
send cloudml2 r970 7 high l200 .04
send cloudml4 r970 4 high p200 .04
mier-connect ssh cloudml4 -- 'cd /public-tools/r993 && prior=r969 sh lane.sh 2 high m200 .04'
