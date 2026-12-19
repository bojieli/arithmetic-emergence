set -eu
get(){
 test -s "$2-$3.npz" && return 0
 mier-connect ssh "$1" -- "test -s /dev/shm/r$2/$3.bin && OPENBLAS_NUM_THREADS=1 python3 - /dev/shm/r$2/$3.bin $4 $5" <extract.py >"$2-$3.part"
 mv "$2-$3.part" "$2-$3.npz"
}
h=.6666666666666666
get cloudml3 1141 rest 0 .5
get cloudml3 1141 axial 0 .5
get cloudml 1147 rest 5 .5
get cloudml 1147 wide 5 .5
get cloudml3 1137 axial 0 .5
get cloudml2 1138 axial 5 .5
get cloudml3 1159 rest 0 $h
get cloudml3 1159 axial 0 $h
get cloudml3 1148 rest 5 $h
get cloudml3 1148 axial 5 $h
get cloudml3 1148 wide 5 $h
get cloudml3 1159b wide 0 $h
