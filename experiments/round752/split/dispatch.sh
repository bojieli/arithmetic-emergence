set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r752 && cd /public-tools/r752 && tar xkf - && ln -s ../r744/weak.npz ../r744/0_2.bin ../r744/2_2.bin . && sh lane.sh $*"
}
send cloudml4 2 tour boost .0003 4 tour boost -.0003 6 tour boost .00015 7 tour boost -.00015 &
send cloudml3 1 uniform boost .0003 3 uniform boost -.0003 6 uniform boost .00015 &
send cloudml5 1 uniform boost -.00015 &
wait
