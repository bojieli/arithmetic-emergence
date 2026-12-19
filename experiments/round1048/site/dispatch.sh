set -eu
send(){
 host=$1;shift
 COPYFILE_DISABLE=1 tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1048 && ln -s /dev/shm/arithmetic-r1048 /public-tools/r1048 && cd /public-tools/r1048 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/mixed.npz /public-tools/r969/pure.npz . 2>/dev/null || exit 1"
}
send cloudml4
mier-connect ssh cloudml4 -- 'cd /public-tools/r1048 && test -r pure.npz && prior=r1006 sh lane.sh 1 rest p200 .04'
send cloudml3
mier-connect ssh cloudml3 -- 'cd /public-tools/r1048 && test -r pure.npz && prior=r1018 sh lane.sh 4 plus p200 .04 5 minus p200 .04'
