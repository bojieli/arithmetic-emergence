set -eu
tar -cf - forecast.txt | mier-connect ssh cloudml 'set -eu; cd /public-tools/r543; tar -xf -;test "$(wc -l <direct.log)" = 8
for gpu in 2 3; do
 test "$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits)" -eq 0
 test ! -e validate$gpu.log
done
for gpu in 2 3; do
 nohup env TMPDIR=$PWD OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$gpu python3 motion.py $gpu >validate$gpu.log 2>&1 </dev/null & echo $!
done'
