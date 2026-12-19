set -eu
p=native_0.394591845_4.bin
./test $p y orig 1e-6 .025 1 10000 200 0 > refine_dt.txt &
./test $p y orig 1e-6 .05 .5 10000 200 0 > refine_h.txt &
./test $p y orig 5e-7 .05 1 10000 200 0 > refine_seed.txt &
./test $p y orig 1e-6 .05 1 10000 200 1 > refine_alt.txt &
./test $p y orig 1e-6 .05 1 10000 200 2 > refine_k2.txt &
./test $p y orig 1e-6 .05 1 10000 400 0 > refine_edge.txt &
wait
./test match.bin y orig 1e-6 .05 1 15000 200 0 > refine_match.txt &
./test native_0.394591845_1.bin y rev 1e-6 .05 1 10000 200 0 > refine_rev.txt &
./test native_0.407_4.bin y orig 1e-6 .05 1 30000 200 0 > refine_407.txt &
./test native_0.412_4.bin y orig 1e-6 .05 1 30000 200 0 > refine_412.txt &
./test native_0.4089_4.bin y orig 1e-6 .05 1 30000 200 0 > refine_4089.txt &
./test native_0.414_4.bin y orig 1e-6 .05 1 30000 200 0 > refine_414.txt &
wait
