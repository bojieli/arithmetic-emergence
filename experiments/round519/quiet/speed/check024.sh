set -eu
tar -cf - check024.py protocol.md | mier-connect ssh cloudml 'set -eu; cd /public-tools/r519; tar -xf - check024.py
for gpu in 2 3; do
  test "$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits)" -eq 0
  test ! -e check024$gpu.log
done
for gpu in 2 3;do
 nohup env TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 python3 check024.py $gpu >check024$gpu.log 2>&1 </dev/null & echo $!
done'
