set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=native run.cu -o radial
while [ $# -gt 0 ]; do
  g=$1; tag=$2; shift 2
  test ! -e "$tag.txt"
  CUDA_VISIBLE_DEVICES=$g nohup sh worker.sh "$tag" </dev/null >"$tag.txt" 2>"$tag.log" &
  echo "$g $! $tag" >>pids
done
cat pids
