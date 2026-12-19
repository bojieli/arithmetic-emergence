set -eu
cp ../r466/fine_0.394591845_1.npz .
OPENBLAS_NUM_THREADS=1 PYTHONPATH=../r466 python3 matchprep.py
p=native_0.394591845_4.bin
for d in y w;do
 ./test match.bin $d orig 1e-6 .05 1 1600 200 0 > match$d.txt &
 ./test $p $d orig 1e-6 .025 1 1600 200 0 > dt$d.txt &
 ./test $p $d orig 1e-6 .05 .5 1600 200 0 > fine$d.txt &
done
wait
for d in y w;do
 ./test $p $d orig 5e-7 .05 1 1600 200 0 > half$d.txt &
 ./test $p $d orig 1e-6 .05 1 1600 200 1 > alt$d.txt &
 ./test $p $d orig 1e-6 .05 1 1600 200 2 > second$d.txt &
done
wait
for d in y w;do
 ./test $p $d orig 1e-6 .05 1 15000 200 0 > long$d.txt &
 ./test native_0.394591845_1.bin $d orig 1e-6 .05 1 15000 200 0 > qlong$d.txt &
 ./test native_0.407_4.bin $d orig 1e-6 .05 1 15000 200 0 > weak$d.txt &
done
wait
