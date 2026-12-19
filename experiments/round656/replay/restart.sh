set -eu
run(){
 h=$1;gpu=$2;round=$3;d=$4;shift 4
 root=/public-tools/r$round
 p=../../round$round/$d
 mier-connect ssh "$h" -- "mkdir -p $root && test ! -e $root/pids"
 scp -O "$p/run.cu" "$p/lane.sh" "$p/"mixed_swap_*.bin "$h:$root/"
 mier-connect ssh "$h" -- "cd $root && sh lane.sh $gpu mixed_swap $*"
}
run cloudml3 3 632 lines .05 1e-05 &
run cloudml4 7 632 lines .05 0 &
run cloudml3 5 633 positive .05 1e-05 7 mixed_swap .05 1e-07 &
run cloudml5 0 636 step .1 1e-05 &
(cd ../../round642/centers;sh send.sh cloudml2 6 1 .1 1e-05) &
wait
