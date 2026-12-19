set -eu
get(){
 [ -s "$2-$3.npz" ] && return 0
 mier-connect ssh "$1" -- "test -s /dev/shm/r$2/$3.bin && OPENBLAS_NUM_THREADS=1 python3 - /dev/shm/r$2/$3.bin $4 $5 $6" <grid.py >"$2-$3.part"
 mv "$2-$3.part" "$2-$3.npz"
}
h=.6666666666666666
get cloudml3 1137 axial 0 .3 .5
get cloudml2 1138 axial 5 .3 .5
get cloudml3 1159 rest 0 0 $h
get cloudml3 1159 axial 0 .3 $h
get cloudml3 1148 rest 5 0 $h
get cloudml3 1148 axial 5 .3 $h
get cloudml3 1148 wide 5 .5 $h
get cloudml3 1159b wide 0 .5 $h
