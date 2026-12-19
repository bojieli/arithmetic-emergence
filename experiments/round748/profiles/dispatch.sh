set -eu
send(){
 host=$1;label=$2;profile=$3;coeff=$4;shift 4
 mkdir -p "$label"
 cp ../../round494/moving/$profile.npz "$label/profile.npz"
 cp "../../round$coeff/0_2.bin" "$label/0_2.bin"
 cp ../../round741/boost/2_2.bin "$label/2_2.bin"
 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh -C "$label" profile.npz 0_2.bin 2_2.bin |mier-connect ssh "$host" -- "mkdir /public-tools/r748$label && cd /public-tools/r748$label && tar xkf - && sh lane.sh $*"
}
send cloudml mixed mixed 741/boost 0 tour rest 1 1 tour boost 1 2 uniform rest 0 3 uniform boost 0 &
send cloudml2 pure pure 741/boost 0 tour rest 1 1 tour boost 1 2 uniform rest 0 3 uniform boost 0 4 tour kick 1 &
send cloudml3 rotor weak 743/ages 3 tour rest 1 6 tour boost 1 &
send cloudml4 rcompact mixed 743/ages 6 tour rest 1 7 tour boost 1 &
wait
