set -eu
./weak native_0.414_4.bin 0 111 .025 1 18000 600 > weak_fardt.txt &
./weak native_0.414_4.bin 0 0 .05 1 60000 600 > weak_generic.txt &
wait
