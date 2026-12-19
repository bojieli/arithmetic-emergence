set -eu
send(){
 host=$1;prior=$2;shift 2
 COPYFILE_DISABLE=1 tar chf - walk.npz screened_0.04_960.npy init.py screen.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1006 && ln -s /dev/shm/arithmetic-r1006 /public-tools/r1006 && cd /public-tools/r1006 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/pure.npz . && test -r pure.npz && test -r weak.npz && sha256sum screened_0.04_960.npy && prior=$prior sh lane.sh $*"
}
send cloudml4 r993 2 plus p200 .04 4 minus p200 .04
mier-connect ssh cloudml4 -- 'cd /public-tools/r1006 && prior=r978 sh lane.sh 1 minus l200 .04'
send cloudml2 r993 7 plus l200 .04
