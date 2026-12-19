set -eu
send(){
 tag=$1;from=$2;shift 2
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh|mier-connect ssh cloudml4 -- "mkdir /public-tools/r793$tag && cd /public-tools/r793$tag && tar xkf - && ln -s ../r787$tag/profile.npz profile.npz && sh lane.sh $from tour boost 1 $1 tour rest 1"
}
send weak 2 3
send mixed 4 5
send pure 6 7
