set -eu
tar -cf - speeds.py protocol.md | mier-connect ssh cloudml 'set -eu; cd /public-tools/r519; tar -xf - speeds.py
for gpu in 2 3; do
  test "$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits)" -eq 0
  test ! -e speed$gpu.log
done
for gpu in 2 3;do
 nohup env TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 python3 speeds.py $gpu >speed$gpu.log 2>&1 </dev/null & echo $!
done'
