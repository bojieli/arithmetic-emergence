set -eu
tar cf - worker.sh zero.bin run.cu |mier-connect ssh cloudml4 -- 'set -e
mkdir /public-tools/r784
cd /public-tools/r784
export TMPDIR=$PWD
tar xkf -
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
for g in 0 1;do
 if [ "$g" = 0 ];then dt=.05;else dt=.025;fi
 nohup sh worker.sh "$g" "$dt" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $dt" >>pids
done
cat pids'
