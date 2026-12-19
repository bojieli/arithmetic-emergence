set -eu
export CUDA_VISIBLE_DEVICES="$1"
while kill -0 "$2" 2>/dev/null;do sleep 5;done
g=$1
shift 2
bash lane2.sh "$g" "$@"
