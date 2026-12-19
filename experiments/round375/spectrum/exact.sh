set -eu
d=$(ssh cloudml 'mktemp -d')
ssh cloudml "cd $d; cat >exact.cpp; g++ -O3 exact.cpp -o exact && ./exact" <exact.cpp |tee exact.txt
