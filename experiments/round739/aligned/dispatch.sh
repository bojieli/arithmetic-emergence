set -eu
send(){
 h=$1;shift
 tar cf - volume.cu lane.sh init?.bin | mier-connect ssh "$h" -- "mkdir /public-tools/r739 && cd /public-tools/r739 && tar xkf - && ln -s ../r733/*.map . && sh lane.sh $*"
}
send cloudml 3 7330 1 0 &
send cloudml2 3 7330 1 1 4 7330 2 1 &
send cloudml3 1 7331 1 0 2 7331 2 0 &
send cloudml4 0 7332 1 0 2 7332 2 0 5 7332 1 1 6 7332 2 1 7 7331 2 1 1 7331 1 1 &
wait
