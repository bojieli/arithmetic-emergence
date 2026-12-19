set -eu
send(){
 host=$1;prior=$2;shift 2
 COPYFILE_DISABLE=1 tar chf - walk.npz screened_0.04_960.npy init.py screen.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1041 && ln -s /dev/shm/arithmetic-r1041 /public-tools/r1041 && cd /public-tools/r1041 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/pure.npz . && test -r pure.npz && test -r weak.npz && sha256sum screened_0.04_960.npy && prior=$prior sh lane.sh $*"
}
send cloudml4 r998 5 plus p200 .04 6 minus p200 .04
