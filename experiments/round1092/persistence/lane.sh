set -eu
export TMPDIR=$PWD
for profile in pure mixed weak;do ln -s /public-tools/r969/$profile.npz .;done
sha256sum -c freeze.sha256
sha256sum -c inputs.sha256
/usr/local/cuda/bin/nvcc -arch=native -std=c++17 -O3 evolve.cu -o evolve
while [ $# -gt 0 ];do
 g=$1;family=$2;motion=$3;shift 3
 nohup bash worker.sh "$g" "$family" "$motion" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $family $motion" >>pids
done
cat pids
