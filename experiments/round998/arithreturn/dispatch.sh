set -eu
send(){
 host=$1;shift
 COPYFILE_DISABLE=1 tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r998 && ln -s /dev/shm/arithmetic-r998 /public-tools/r998 && cd /public-tools/r998 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/mixed.npz /public-tools/r969/pure.npz . 2>/dev/null || exit 1"
}
send cloudml5
mier-connect ssh cloudml5 -- 'cd /public-tools/r998 && test -r pure.npz && test -r mixed.npz && prior=r978 sh lane.sh 0 rest p200 .04 3 plus p200 .04 1 minus p200 .04 2 minus m200 .04'
send cloudml4
mier-connect ssh cloudml4 -- 'cd /public-tools/r998 && test -r mixed.npz && test -r weak.npz && prior=r959 sh lane.sh 0 rest m200 .04 7 plus m200 .04 5 rest l200 .04 6 plus l200 .04 && prior=r978 sh lane.sh 3 minus l200 .04'
