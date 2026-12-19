set -eu
sed -e 's/t<=4\*steps/t<=16*steps/g;s/t==4\*steps/t==16*steps/g;s/t==0||t==steps||t==2\*steps||t==16\*steps/t%steps==0/' gauss.cpp >long.cpp
g++ -O3 -march=native long.cpp -o long
for f in 0 .25 .5 1 2;do
 for L in 480 640; do echo 20 8 $L 1 1 $f;done
done |xargs -P 10 -n 6 sh -c './long "$@" > "out$3_$6"' job
cat out[0-9]* >long.txt
