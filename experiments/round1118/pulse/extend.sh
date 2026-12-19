set -eu
sed 's/t<=8000\*K/t<=8010*K/' pulse.cpp >extended.cpp
clang++ -O3 -ffast-math -std=c++17 extended.cpp -o extended
for config in '1 .1 70' '1 .1 60' '1 .1 80' '1 .05 70' '.5 .05 70';do
 set -- $config
 ./extended "$@" 600 0 >$1_$2_$3.ref &
done
wait
for a in .0001 -.0001; do
 ./pulse 1 .1 70 600 "$a" >1_.1_70_600_$a.dat &
done
wait
