set -eu
cd "$(dirname "$0")"
for r in 1 2;do
 d=$(cat host$r)
 ssh cloudml "cd $d && cp $(cat ../../round379/relax/host$r)/vary . && CUDA_VISIBLE_DEVICES=$((r+1)) OPENBLAS_NUM_THREADS=1 python3 -" <verify.py >verify$r.txt
 cat verify$r.txt
done
