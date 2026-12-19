set -eu
d=$(ssh cloudml 'mktemp -d')
echo "$d"
ssh cloudml "cd $d; cat >test.cpp; g++ -O3 -march=native test.cpp -o test" <test.cpp
ssh cloudml "cd $d; for n in 10 20 40 80; do for a in .02 .04; do for s in 373 374 375; do echo \$n \$s \$a .125; if test \$n = 20;then echo \$n \$s \$a .0625;fi; done; done; done |xargs -P 22 -n 4 ./test" >results.txt
