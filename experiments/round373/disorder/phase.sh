set -eu
d=$(ssh cloudml 'mktemp -d')
echo "$d"
ssh cloudml "cd $d; cat >phase.cpp; g++ -O3 -march=native phase.cpp -o test" <phase.cpp
ssh cloudml "cd $d; for n in 20 40 80; do for amp in .02 .04; do for s in 373 374 375; do echo \$n \$s \$amp .125; if test \$n = 20;then echo \$n \$s \$amp .0625;fi; done; done; done |xargs -P 20 -n 4 ./test" >phase.txt
