set -eu
send(){
 host=$1;shift
 COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh|mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1079 && ln -s /dev/shm/arithmetic-r1079 /public-tools/r1079 && cd /public-tools/r1079 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/pure.npz /public-tools/r969/mixed.npz /public-tools/r969/2_2.bin . && test -r mixed.npz && test -r weak.npz && test -r pure.npz && test -r 2_2.bin && sh lane.sh $*"
}
send cloudml2 1 80 l200 .02 2 80 m200 .02 5 80 p200 .02
send cloudml4 1 100 l200 .02 4 100 m200 .02 5 100 p200 .02 6 200 m200 .01
send cloudml3 6 160 m200 .02 7 160 p200 .02
send cloudml5 3 160 l200 .02
