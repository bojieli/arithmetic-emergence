set -eu
cp ../r478/native_0.388_4.npz .
OPENBLAS_NUM_THREADS=1 python3 prep.py
./project native_0.388_4.bin y orig 1e-6 .05 1 24000 200 0 > sat_dip.dat &
./project native_0.388_4.bin y orig 1e-6 .025 1 12000 200 0 > sat_dipdt.dat &
./test native_0.388_4.bin w orig 1e-6 .05 1 16000 200 0 > dipw.txt &
wait
