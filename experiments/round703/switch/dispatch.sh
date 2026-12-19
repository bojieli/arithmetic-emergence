set -eu
dispatch(){
 tar cf - run.cu pair.sh basis.bin "$3.bin" |mier-connect ssh "$1" -- "mkdir /public-tools/r703 && cd /public-tools/r703 && tar xkf - && sh pair.sh $2 $3"
}
dispatch cloudml2 0 lo1 &
dispatch cloudml3 0 lo2 &
dispatch cloudml4 0 hi1 &
dispatch cloudml5 3 hi2 &
wait
