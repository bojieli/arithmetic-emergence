set -eu
for name in extract drive demod;do
 (if [ "$name" != extract ];then sed '/^for i in range(0,len(d)/,$d' extract.py; tail -n +2 "$name.py"; else cat extract.py;fi) | mier-connect ssh cloudml -- 'OPENBLAS_NUM_THREADS=1 python3 -' >"$name.txt"
done
mier-connect ssh cloudml -- 'OPENBLAS_NUM_THREADS=1 python3 -' <oddmeasure.py >oddmeasure.txt
