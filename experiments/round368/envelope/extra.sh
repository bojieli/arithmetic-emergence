set -eu
export OPENBLAS_NUM_THREADS=1
python3 modify.py
g++ -O3 -march=native gauss.cpp -o gauss
for R in 20 80;do
 for mode in 0 1 2;do
  for f in 0 .25 .5 1 2 4;do
   for p in '8 144 1' '8 240 1' '4 144 1';do echo $R $p $mode $f;done
  done
 done
done | xargs -P 16 -n 6 sh -c './gauss "$@" > "ga$1_$2_$3_$4_$5_$6"' job
cat ga[0-9]* >expanded.txt
