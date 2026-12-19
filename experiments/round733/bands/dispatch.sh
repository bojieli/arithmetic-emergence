set -eu
send(){
 host=$1;seed=$2;shift 2
 tar cf - volume.cu init*.bin lane.sh "${seed}"_*.map $(if test "$host" = cloudml4;then echo 7331_*.map;fi)|mier-connect ssh "$host" -- "mkdir /public-tools/r733 && cd /public-tools/r733 && tar xkf - && sh lane.sh $*"
}
send cloudml 7330 2 7330 1 0 3 7330 2 0 &
send cloudml2 7330 3 7330 1 1 4 7330 2 1 &
send cloudml3 7331 1 7331 1 0 3 7331 2 0 &
send cloudml4 7332 0 7332 1 0 2 7332 2 0 5 7332 1 1 6 7332 2 1 7 7331 2 1 &
send cloudml5 7331 1 7331 1 1 &
wait
