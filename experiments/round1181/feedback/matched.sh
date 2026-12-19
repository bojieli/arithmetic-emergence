set -eu
sed 's/p->mode?ref\*4:n/n/' fast.cpp > matched.cpp
clang++ -O3 -std=c++17 matched.cpp -o matched
sed 's@\./fast@./matched@' run.py | python3 -u >matched.log
