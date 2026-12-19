set -eu
export OPENBLAS_NUM_THREADS=1
for p in 5 7 11 13;do
(
g++ -O3 -march=native -ffast-math -DPRIME=$p channels.cpp -o ch$p
for spec in "4 .4 .02 1600" "4 .4 .01 1600";do
set -- $spec
id=p${p}_0.9493895_0.1_160_$1
python3 prep.py $id.npz $2 file$p
./ch$p $2 $3 $4 <file$p >${id}_$2_$3.chan
done
) &
done
wait
