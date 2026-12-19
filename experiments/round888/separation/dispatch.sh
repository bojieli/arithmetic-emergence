set -eu
send(){
 host=$1;prior=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r888 && cd /public-tools/r888 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && if test -r ../r863/pure.npz;then ln -s ../r863/pure.npz .;else ln -s ../r869/pure.npz .;fi && test -r pure.npz && prior=$prior sh lane.sh $*"
}
send cloudml3 r863 4 pair m200 .04 5 inverse m200 .04
send cloudml4 r882 2 pair l200 .04 3 inverse l200 .04
send cloudml2 r883 5 pair p200 .04 6 inverse p200 .04
