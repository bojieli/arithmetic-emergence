set -eu
export OPENBLAS_NUM_THREADS=1
python3 init.py
g++ -O3 -march=native evolve.cpp -o evolve
for l in 1.0 1.2;do for m in 0 1;do for e in 0 0.001;do for pair in 0.5:.1 0.5:.05 0.25:.05;do
 h=${pair%:*};dt=${pair#*:}
 ./evolve $h $dt $m init${l}_${h}_${e}.bin >x${l}_${m}_${e}_${h}_${dt}.txt &
done;done;done;done
wait
wc -l x*.txt
