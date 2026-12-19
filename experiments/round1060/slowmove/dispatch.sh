set -eu
send(){
 host=$1;prior=$2;shift 2
 COPYFILE_DISABLE=1 tar chf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1060 && ln -s /dev/shm/arithmetic-r1060 /public-tools/r1060 && cd /public-tools/r1060 && tar xkf - && ln -s /public-tools/r969/mixed.npz /public-tools/r969/pure.npz . && test -r pure.npz && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml4 r1032 3 plus p200 .04 0 minus p200 .04
send cloudml3 r1046 6 plus m200 .04 7 minus m200 .04
