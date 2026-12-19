set -eu
for tag in 32 58;do
 c++ -O3 -std=c++17 -DVEL=.$tag make.cpp -o make$tag
 for k in 1 2;do ./make$tag "$k" .08 .008 "${k}_$tag";done
done
