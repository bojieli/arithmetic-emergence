set -eu
export OPENBLAS_NUM_THREADS=1
g++ -O3 -march=native -ffast-math -DPRIME=13 wells.cpp -o wells
for spec in '0.1_160_4 .02' '0.1_160_4 .01' '0.2_160_6 .02' '0.2_160_first_4 .02';do
(
set -- $spec
id=p13_0.9493895_$1
python3 prep.py "$id.npz" .4 $id.$2.bin
./wells .4 $2 3200 <$id.$2.bin >${id}_$2.well
) &
done
wait
