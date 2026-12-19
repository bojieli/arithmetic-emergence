set -eu
python3 mix.py
clang++ -O3 -ffast-math -std=c++17 mix.cpp -o mix
for u in .25 .5 .75;do
 ./mix 1 0 70 .009208151015845567 1 .05 0 600 "$u" >data/u${u}_1_0.05_0_0.bin 2>data/u${u}_1_0.05_0_0.energy &
 for s in 200 600;do
 for a in 0.001 -0.001;do
 n=data/u${u}_1_0.05_${a}_$s
 ./mix 1 0 70 .009208151015845567 1 .05 "$a" "$s" "$u" >$n.bin 2>$n.energy &
 done
 wait
 done
 echo "$u"
done
