set -eu
send(){
 host=$1;shift
 COPYFILE_DISABLE=1 tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r985 && ln -s /dev/shm/arithmetic-r985 /public-tools/r985 && cd /public-tools/r985 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/mixed.npz /public-tools/r969/pure.npz . 2>/dev/null || exit 1"
}
send cloudml2
mier-connect ssh cloudml2 -- 'cd /public-tools/r985 && test -r weak.npz && test -r pure.npz && prior=r969 sh lane.sh 1 rest l200 .02 2 plus l200 .02 3 rest p200 .02 4 plus p200 .02 5 minus p200 .02 && prior=r970 sh lane.sh 6 minus l200 .02'
send cloudml3
mier-connect ssh cloudml3 -- 'cd /public-tools/r985 && test -r mixed.npz && prior=r947 sh lane.sh 0 rest m200 .02 2 plus m200 .02 3 minus m200 .02'
