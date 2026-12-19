set -eu
export OPENBLAS_NUM_THREADS=1
python3 init.py
g++ -O3 -march=native wave.cpp -o wave
for R in 16 20 40 80 160; do
 for mode in 0 1 2 3 4; do
  for p in '8 96 1' '8 96 2' '4 96 1' '8 144 1';do
   echo $R $p $mode
  done
 done
done | xargs -P 16 -n 5 sh -c './wave "$@" > "res$1_$2_$3_$4_$5"' job
cat res* >data.txt
