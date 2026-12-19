set -eu
cd /public-tools/r497
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1
while ps -p "$1" -o args= |grep -q 'python3 long.py'; do sleep 10;done
CUDA_VISIBLE_DEVICES=$2 python3 ec.py "$3"
