set -eu
g++ -O3 -ffast-math -march=native torque.cpp -o torque
for w in 0.407 0.414; do
 for rule in 0 1; do
 ./torque 1 .05 $rule i${w}_1.0.bin 400 2000 >torque_${w}_${rule}.txt
 done
done
./torque 1 .05 0 i0.407_1.0.bin 400 2000 .36 .15 >torque_free.txt
