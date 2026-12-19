set -eu
p=native_0.394591845_4.bin
./project $p y orig 1e-6 .05 1 100000 200 0 > ext_base.dat &
./project $p y orig 5e-7 .05 1 100000 200 0 > ext_half.dat &
./project $p y orig 1e-6 .025 1 100000 200 0 > ext_dt.dat &
./test native_0.414_4.bin y orig 1e-6 .05 1 150000 200 0 > ext414.txt &
./test native_0.412_4.bin y orig 1e-6 .05 1 75000 200 0 > ext412.txt &
./project native_0.407_4.bin y orig 1e-6 .05 1 75000 200 0 > ext_407.dat &
wait
