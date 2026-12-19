set -eu
sed -e 's/for speed in \[.016,.008\]/for speed in [.032]/' -e 's/for i in (\[0,2\] if gpu==2 else \[1,3\])/for i in [gpu]/' motion.py >reach.py
tar -cf - reach.py prediction.txt | mier-connect ssh cloudml 'set -eu; cd /public-tools/r543; tar -xf -
for gpu in 2 3; do
 test "$(wc -l <validate$gpu.log)" = 4
 test "$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits)" -eq 0
 test ! -e reach$gpu.log
done
for gpu in 2 3; do
 nohup env TMPDIR=$PWD OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$gpu python3 reach.py $gpu >reach$gpu.log 2>&1 </dev/null & echo $!
done'
