set -eu
send(){
 host=$1;prior=$2;shift 2
 COPYFILE_DISABLE=1 tar chf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r1055 && cd /public-tools/r1055 && tar xkf - && ln -s ../r969/pure.npz . && test -r pure.npz && prior=$prior sh lane.sh $*"
}
send cloudml5 r1037 1 rest p200 .02 2 plus p200 .02
send cloudml4 r1037 7 minus p200 .02
