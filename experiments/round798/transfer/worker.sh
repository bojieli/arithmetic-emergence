set -eu
export CUDA_VISIBLE_DEVICES=$1
run(){
 while :;do
  used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
  sleep 10
 done
 bash run.sh "$1" "$2" .04 .02 1 240
}
run tour "$3"
case "$3" in
 .15) run tour 0;run balanced 0;;
 .30) run tour .50;run balanced .50;;
esac
run balanced "$3"
echo DONE
