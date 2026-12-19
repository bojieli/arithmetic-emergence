set -eu
send(){
 host=$1;prior=$2;shift 2
 src=r840;pure=r869;dir='mkdir /public-tools/r969'
 if test "$host" = cloudml3;then pure=r526;fi
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r969 && ln -s /dev/shm/arithmetic-r969 /public-tools/r969';fi
 tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r969 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=$prior sh lane.sh $*"
}
send cloudml2 r938 1 rest l200 .04 2 plus l200 .04
send cloudml5 r938 3 minus l200 .04
send cloudml3 r948 4 rest m200 .04 5 plus m200 .04
send cloudml4 r948 2 minus m200 .04
mier-connect ssh cloudml2 -- 'cd /public-tools/r969 && prior=r957 sh lane.sh 3 rest p200 .04 4 plus p200 .04 5 minus p200 .04'
