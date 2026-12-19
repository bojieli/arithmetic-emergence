set -eu
sed 's/9600/1400/;s/8000\*K/100*K/' fixed.cpp >short.cpp
clang++ -O3 -ffast-math -std=c++17 short.cpp -o short
mkdir -p shortdata
for u in 0 1;do
 for d in 1 2 4 8 16;do ./short "$u" "$d" 1 .05 1 70 0 >shortdata/${u}_$d;done
done
