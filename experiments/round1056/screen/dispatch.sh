set -eu
send(){
 host=$1;prior=$2;shift 2
 COPYFILE_DISABLE=1 tar chf - walk.npz screened_0.04_960.npy init.py screen.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1056 && ln -s /dev/shm/arithmetic-r1056 /public-tools/r1056 && cd /public-tools/r1056 && tar xkf - && ln -s /public-tools/r969/mixed.npz . && test -r mixed.npz && sha256sum screened_0.04_960.npy && prior=$prior sh lane.sh $*"
}
send cloudml2 r1018 0 plus m200 .04
send cloudml4 r1032 4 minus m200 .04
