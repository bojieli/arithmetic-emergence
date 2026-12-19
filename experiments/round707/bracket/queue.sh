set -eu
dispatch(){
 tar cf - run.cu pair.sh basis.bin "$3.bin" |mier-connect ssh "$1" -- "mkdir /public-tools/r707 && cd /public-tools/r707 && tar xkf - && sh pair.sh $2 $3"
}
dispatch cloudml2 2 a &
dispatch cloudml3 3 b &
dispatch cloudml4 5 c &
dispatch cloudml 3 d &
wait
