set -eu
export OPENBLAS_NUM_THREADS=1
id=p13_0.9493895_0.2_160_first_4
python3 prep.py "$id.npz" .2 $id.ref.bin
./wells .2 .02 3000 <$id.ref.bin >${id}.dx2.test &
sed "s/{tag}_4.npz/{tag}_first_4.npz/;s/{tag}_{N}.npz/{tag}_first_{N}.npz/" higher.py >first6.py
python3 first6.py 13 0 .2 160 6 >first6.log
id=p13_0.9493895_0.2_160_first_6
python3 prep.py "$id.npz" .4 $id.bin
./wells .4 .02 3000 <$id.bin >$id.test
wait
