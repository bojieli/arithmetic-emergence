set -eu
send(){
 host=$1;prior=$2;shift 2
 COPYFILE_DISABLE=1 tar cf - walk.npz init.py local.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1004 && ln -s /dev/shm/arithmetic-r1004 /public-tools/r1004 && cd /public-tools/r1004 && tar xkf - && ln -s /public-tools/r969/pure.npz . && test -r pure.npz && prior=$prior sh lane.sh $*"
}
send cloudml3 r997 4 plus p200 .04 5 minus p200 .04
send cloudml2 r959 0 rest p200 .04
