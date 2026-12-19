set -eu
export CUDA_VISIBLE_DEVICES=$1
shift
while [ $# -gt 0 ];do
 job=$1;T=$2;shift 2
 bash run.sh high "$job" .04 .02 2 2
 echo pilot
 bash run.sh high "$job" .04 .02 "$T" 2
 echo "$job $T done"
done
echo DONE
