set -eu
fetch(){
 mier-connect ssh "$1" -- "OPENBLAS_NUM_THREADS=1 python3 - /dev/shm/r$2/$3.bin $4 $5" <collect.py >"$2-$3.npz"
}
fetch cloudml3 1141 rest 0 0
fetch cloudml3 1141 axial 0 .5
fetch cloudml 1147 rest 5 0
fetch cloudml 1147 wide 5 .5
fetch cloudml2 1142 rest 5 0
fetch cloudml2 1142 scaled 5 .5
