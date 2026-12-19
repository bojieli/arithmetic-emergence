set -eu
send(){
 h=$1;shift
 tar cf - volume.cu init.bin lane.sh "$1"_*.map |mier-connect ssh "$h" -- "mkdir /public-tools/r730 && cd /public-tools/r730 && tar xkf - && sh lane.sh $2 $1 '' $3 $4 '$5'"
}
send cloudml2 7300 3 4 0 '' &
send cloudml3 7301 3 0 1 2 &
wait
