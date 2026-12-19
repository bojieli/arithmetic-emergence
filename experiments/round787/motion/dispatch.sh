set -eu
send(){
 tag=$1;from=$2;shift 2
 extra=''
 if [ "$tag" = pure ];then extra='-C ../../round494/moving pure.npz';fi
 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh 0_2.bin $extra |mier-connect ssh cloudml4 -- "mkdir /public-tools/r787$tag && cd /public-tools/r787$tag && tar xkf - && ln -s $from profile.npz && sh lane.sh $*"
}
send weak ../r753/weak.npz 2 tour rest 1 3 tour boost 1
send mixed ../r764/mixed.npz 4 tour rest 1 5 tour boost 1
send pure pure.npz 6 tour rest 1 7 tour boost 1
