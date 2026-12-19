set -eu
sed 's/9600/17600/;s/8000\*K/16024*K/' step.cpp >long.cpp
clang++ -O3 -ffast-math -std=c++17 long.cpp -o long
for w in 70 80 60; do
 ./long 1 .1 "$w" 600 0 >long$w.ref &
 for s in 200 600; do
 for a in .001 -.001;do
 ./long 1 .1 "$w" "$s" "$a" >long${w}_${s}_$a.dat &
 done
 done
 wait
 echo "$w complete"
done
