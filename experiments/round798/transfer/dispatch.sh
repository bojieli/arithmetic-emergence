set -eu
send(){
 tag=$1;shift
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh cloudml4 -- "mkdir /public-tools/r798$tag && cd /public-tools/r798$tag && tar xkf - && ln -s ../r787$tag/profile.npz profile.npz && sh lane.sh $*"
}
send mixed 2 tour .15 1 3 tour .30 1 4 tour .42 1
send pure 5 tour .15 1 6 tour .30 1 7 tour .42 1
