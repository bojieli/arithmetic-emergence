set -eu
sed 's/double A=.009208151015845567/double A=0/' pulse.cpp >blank.cpp
clang++ -O3 -ffast-math -std=c++17 blank.cpp -o blank
for s in 50 100 200 600;do
 ./blank 1 .1 70 "$s" .001 >blank$s.dat &
done
wait
for s in 50 100;do
 cp 1_.1_70_600_0.dat 1_.1_70_${s}_0.dat
 for a in -.001 .001; do
 ./pulse 1 .1 70 "$s" "$a" >1_.1_70_${s}_$a.dat &
 done
done
wait
for w in 60 80;do
 ./extended .5 .05 "$w" 600 0 >.5_.05_$w.ref &
 for a in -.001 .001;do
 ./pulse .5 .05 "$w" 600 "$a" >.5_.05_${w}_600_$a.dat &
 done
 wait
 head -8001 .5_.05_$w.ref >.5_.05_${w}_600_0.dat
done
