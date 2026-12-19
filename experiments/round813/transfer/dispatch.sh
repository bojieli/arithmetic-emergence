set -eu
send(){
 host=$1;tag=$2;law=$3;shift 3
 tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh -C ../../round494/moving "$tag.npz" |mier-connect ssh "$host" -- "mkdir /public-tools/r813 && cd /public-tools/r813 && tar xkf - && ln -s $tag.npz profile.npz && sh lane.sh $1 $law .30 0 $2 $law .30 .0003 $3 $law .30 -.0003 $4 $law .50 0 $5 $law .50 .0003 $6 $law .50 -.0003"
}
send cloudml3 mixed balanced 1 3 4 5 6 7 &
send cloudml4 pure balanced 2 3 4 5 6 7 &
wait
