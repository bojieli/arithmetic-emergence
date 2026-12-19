set -eu
export OPENBLAS_NUM_THREADS=1
sed 's/240\/h/400\/h/g;s/i\*h>160/i*h>320/g;s/i\*h-160/i*h-320/g' wells.cpp >far.cpp
sed 's/240\/h/400\/h/g' prep.py >far.py
g++ -O3 -march=native -ffast-math -DPRIME=13 far.cpp -o far
for spec in '0.2_160_first_4 .01 wells prep' '0.2_160_first_4 .02 far far' '0.2_160_second_4 .02 wells prep';do
(
set -- $spec
id=p13_0.9493895_$1
python3 $4.py "$id.npz" .4 $id.$2.$3.bin
./$3 .4 $2 3000 <$id.$2.$3.bin >${id}_$2.$3.test
) &
done
sed "s/for mode in .*/for mode in ('first',):/" alternate.py >focus.py
python3 focus.py 13 0 .1 160 4 >focus.log
id=p13_0.9493895_0.1_160_first_4
python3 prep.py "$id.npz" .4 $id.bin
./wells .4 .02 3000 <$id.bin >${id}.test
wait
