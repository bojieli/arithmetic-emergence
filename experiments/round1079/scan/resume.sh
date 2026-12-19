set -eu
send(){
 host=$1;shift
 COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh|mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1079b && ln -s /dev/shm/arithmetic-r1079b /public-tools/r1079b && cd /public-tools/r1079b && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/pure.npz /public-tools/r969/mixed.npz /public-tools/r969/2_2.bin . && test -r mixed.npz && test -r weak.npz && test -r pure.npz && test -r 2_2.bin && sh lane.sh $*"
}
send cloudml2 1 100 l200 .02 2 100 m200 .02 3 100 p200 .02 4 140 p200 .02 5 160 l200 .02
send cloudml3 1 200 m200 .01 6 200 l200 .01 7 80 m200 .01
